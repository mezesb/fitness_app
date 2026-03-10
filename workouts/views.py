from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.contrib.auth.views import LoginView
from .models import Workout, Exercise, ExerciseSet, ExerciseTemplate, WorkoutTemplate, WorkoutTemplateExercise
from .forms import WorkoutForm, ExerciseForm, ExerciseSetForm, CustomUserCreationForm


# ── WELCOME / HOME ──────────────────────────────────────────────────────────

def home(request):
    """Kezdőlap – ha már be van jelentkezve, rögtön a főoldalra kerül."""
    if request.user.is_authenticated:
        return redirect('workouts:homepage')
    return render(request, 'workouts/welcome_page.html')


# ── AUTH ─────────────────────────────────────────────────────────────────────

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('workouts:homepage')
    else:
        form = CustomUserCreationForm()
    return render(request, 'workouts/signup.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'workouts/login.html'

    def get_success_url(self):
        return reverse_lazy('workouts:homepage')


@require_POST
def logout_view(request):
    """Valódi kijelentkezés – törli a session-t."""
    logout(request)
    return redirect('workouts:welcome_page')


# ── FŐOLDAL ──────────────────────────────────────────────────────────────────

@login_required
def homepage(request):
    return render(request, 'workouts/homepage.html')


# ── EDZÉSEK ──────────────────────────────────────────────────────────────────

@login_required
def add_workout(request):
    """Új edzés létrehozása."""
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout_template = form.cleaned_data.get('workout_template')

            if workout_template:
                workout.workout_template = workout_template
                workout.save()

                for template_exercise in WorkoutTemplateExercise.objects.filter(workout_template=workout_template):
                    new_exercise = Exercise.objects.create(
                        workout=workout,
                        template=template_exercise.exercise
                    )
                    for set_num in range(1, template_exercise.sets + 1):
                        ExerciseSet.objects.create(
                            exercise=new_exercise,
                            set_number=set_num,
                            repetitions=template_exercise.repetitions,
                            weight=5,
                            intensity='medium'
                        )
                return redirect('workouts:template_edit_exercises', workout_id=workout.id)
            else:
                workout.save()
                return redirect('workouts:add_exercise', workout_id=workout.id)
    else:
        form = WorkoutForm()

    templates = WorkoutTemplate.objects.all()
    return render(request, 'workouts/new_workout.html', {'form': form, 'templates': templates})


@login_required
def add_exercise(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    exercises = workout.exercises.all()
    form = ExerciseForm()

    if request.method == 'POST':
        form = ExerciseForm(request.POST)
        if form.is_valid():
            exercise = form.save(commit=False)
            exercise.workout = workout
            exercise.save()

            sets_count = form.cleaned_data.get('sets', 1)
            repetitions = form.cleaned_data.get('repetitions', 0)
            weight = request.POST.get('weight', 5)

            for i in range(1, sets_count + 1):
                ExerciseSet.objects.create(
                    exercise=exercise,
                    set_number=i,
                    repetitions=repetitions,
                    weight=weight,
                    intensity='medium'
                )

            return redirect('workouts:add_exercise', workout_id=workout.id)

    return render(request, 'workouts/add_exercise.html', {
        'workout': workout,
        'exercises': exercises,
        'form': form
    })


@login_required
def my_workouts(request):
    workouts = Workout.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'workouts/my_workouts.html', {'workouts': workouts})


@login_required
def workout_detail(request, workout_id):
    """Eldönti, hogy sablonos vagy egyéni edzés szerkesztőre navigál."""
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    if workout.workout_template is not None:
        return redirect('workouts:edit_template_edit_exercises', workout_id=workout.id)
    else:
        return redirect('workouts:edit_exercises', workout_id=workout.id)

@login_required
def edit_exercises(request, workout_id):
    """Egyéni (sablon nélküli) edzés szerkesztése."""
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    exercises = workout.exercises.all()

    if request.method == 'POST':
        for exercise in exercises:
            for set_obj in exercise.sets.all():
                set_obj.repetitions = request.POST.get(f'repetitions_{set_obj.id}', set_obj.repetitions)
                weight_value = request.POST.get(f'weight_{set_obj.id}')
                if weight_value:
                    set_obj.weight = float(weight_value)
                set_obj.intensity = request.POST.get(f'intensity_{set_obj.id}', set_obj.intensity)
                set_obj.save()
        return redirect('workouts:my_workouts')

    for exercise in exercises:
        previous_exercise = Exercise.objects.filter(
            workout__user=request.user,
            template=exercise.template,
            workout__created_at__lt=workout.created_at
        ).order_by('-workout__created_at').first()
        exercise.previous_sets = previous_exercise.sets.all() if previous_exercise else None

    form = ExerciseForm()
    return render(request, 'workouts/edit_exercises.html', {
        'workout': workout,
        'exercises': exercises,
        'form': form
    })



@login_required
def template_edit_exercises(request, workout_id):
    """Új sablon alapú edzés – súlyok és intenzitás beállítása."""
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    exercises = workout.exercises.all()

    if request.method == 'POST':
        for exercise in exercises:
            for set_obj in exercise.sets.all():
                set_obj.repetitions = request.POST.get(f'repetitions_{set_obj.id}', set_obj.repetitions)
                weight_value = request.POST.get(f'weight_{set_obj.id}')
                if weight_value:
                    set_obj.weight = float(weight_value)
                set_obj.intensity = request.POST.get(f'intensity_{set_obj.id}', set_obj.intensity)
                set_obj.save()
        return redirect('workouts:homepage')

    return render(request, 'workouts/template_edit_exercises.html', {
        'workout': workout,
        'exercises': exercises
    })


@login_required
def edit_template_edit_exercises(request, workout_id):
    """Meglévő sablon alapú edzés szerkesztése."""
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    exercises = workout.exercises.all()

    if request.method == 'POST':
        for exercise in exercises:
            for set_obj in exercise.sets.all():
                set_obj.repetitions = request.POST.get(f'repetitions_{set_obj.id}', set_obj.repetitions)
                weight_value = request.POST.get(f'weight_{set_obj.id}')
                if weight_value:
                    set_obj.weight = float(weight_value)
                set_obj.intensity = request.POST.get(f'intensity_{set_obj.id}', set_obj.intensity)
                set_obj.save()
        return redirect('workouts:my_workouts')

    return render(request, 'workouts/edit_template_edit_exercises.html', {
        'workout': workout,
        'exercises': exercises
    })


# ── TÖRLÉS ───────────────────────────────────────────────────────────────────

@login_required
def delete_exercise(request, exercise_id):
    exercise = get_object_or_404(Exercise, id=exercise_id, workout__user=request.user)
    workout_id = exercise.workout.id
    exercise.delete()
    return redirect(reverse('workouts:add_exercise', args=[workout_id]))


@login_required
def delete_workout(request, pk):
    workout = get_object_or_404(Workout, id=pk, user=request.user)
    if request.method == 'POST':
        workout.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)
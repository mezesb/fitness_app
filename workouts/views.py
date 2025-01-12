from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.views.generic.edit import UpdateView, DeleteView
from .models import Workout, Exercise, ExerciseTemplate
from .forms import WorkoutForm, ExerciseForm, CustomUserCreationForm
from django.contrib.auth.models import User

# Kezdőlap
def home(request):
    return render(request, 'workouts/home.html')

# Felhasználói regisztráció
def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            if User.objects.filter(email=form.cleaned_data['email']).exists():
                form.add_error('email', 'Ezzel az e-mail címmel már létezik felhasználó.')
                return render(request, 'registration/signup.html', {'form': form})
            user = form.save()
            login(request, user)
            return redirect('workouts:workout_list')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

# Edzések listázása
def workout_list(request):
    workouts = Workout.objects.all()
    return render(request, 'workouts/workout_list.html', {'workouts': workouts})

# Új edzés hozzáadása
def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save()
            return redirect('workouts:workout_detail', workout_id=workout.id)
    else:
        form = WorkoutForm()
    return render(request, 'workouts/add_workout.html', {'form': form})

# Edzés részletei
def workout_detail(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id)
    exercises = workout.exercises.select_related('template')
    if request.method == 'POST':
        form = ExerciseForm(request.POST)
        if form.is_valid():
            exercise = form.save(commit=False)
            exercise.workout = workout
            exercise.save()
            return redirect('workouts:workout_detail', workout_id=workout.id)
    else:
        form = ExerciseForm()
    return render(request, 'workouts/workout_detail.html', {'workout': workout, 'exercises': exercises, 'form': form})

# Edzés szerkesztése
class WorkoutUpdateView(UpdateView):
    model = Workout
    form_class = WorkoutForm
    template_name = 'workouts/update_workout.html'
    success_url = reverse_lazy('workouts:workout_list')

# Edzés törlése
class WorkoutDeleteView(DeleteView):
    model = Workout
    template_name = 'workouts/confirm_delete.html'
    success_url = reverse_lazy('workouts:workout_list')

# Gyakorlat szerkesztése
class ExerciseUpdateView(UpdateView):
    model = Exercise
    form_class = ExerciseForm
    template_name = 'workouts/update_exercise.html'

    def get_success_url(self):
        return reverse_lazy('workouts:workout_detail', kwargs={'workout_id': self.object.workout.id})

# Gyakorlat törlése
class ExerciseDeleteView(DeleteView):
    model = Exercise
    template_name = 'workouts/confirm_delete.html'

    def get_success_url(self):
        return reverse_lazy('workouts:workout_detail', kwargs={'workout_id': self.object.workout.id})

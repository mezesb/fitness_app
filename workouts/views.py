from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.views.generic.edit import UpdateView, DeleteView
from .models import Workout, Exercise
from .forms import WorkoutForm, ExerciseForm, CustomUserCreationForm
from django.contrib import messages

# Edzések listázása
def workout_list(request):
    workouts = Workout.objects.all()  # Az összes edzés lekérdezése
    return render(request, 'workouts/workout_list.html', {'workouts': workouts})

# Új edzés hozzáadása
def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)  # Form adatok kezelése
        if form.is_valid():
            workout = form.save()  # Form mentése az adatbázisba
            return redirect('workout_detail', workout_id=workout.id)  # Átirányítás az edzés részleteihez
    else:
        form = WorkoutForm()  # Üres form megjelenítése
    return render(request, 'workouts/add_workout.html', {'form': form})

# Edzés részletei és gyakorlatok hozzáadása
def workout_detail(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id)  # Az edzés lekérdezése
    exercises = workout.exercise_set.all()  # Kapcsolódó gyakorlatok lekérdezése
    if request.method == 'POST':
        form = ExerciseForm(request.POST)
        if form.is_valid():
            exercise = form.save(commit=False)
            exercise.workout = workout  # Kapcsolat az edzéssel
            exercise.save()  # Mentés az adatbázisba
            return redirect('workout_detail', workout_id=workout.id)
    else:
        form = ExerciseForm()
    return render(request, 'workouts/workout_detail.html', {
        'workout': workout,
        'exercises': exercises,
        'form': form,
    })

# Edzés szerkesztése
class WorkoutUpdateView(UpdateView):
    model = Workout
    form_class = WorkoutForm
    template_name = 'workouts/update_workout.html'
    success_url = reverse_lazy('workout_list')

# Edzés törlése
class WorkoutDeleteView(DeleteView):
    model = Workout
    template_name = 'workouts/confirm_delete.html'
    success_url = reverse_lazy('workout_list')

# Gyakorlat szerkesztése
class ExerciseUpdateView(UpdateView):
    model = Exercise
    form_class = ExerciseForm
    template_name = 'workouts/update_exercise.html'

    def get_success_url(self):
        return reverse_lazy('workout_detail', kwargs={'workout_id': self.object.workout.id})

# Gyakorlat törlése
class ExerciseDeleteView(DeleteView):
    model = Exercise
    template_name = 'workouts/confirm_delete.html'

    def get_success_url(self):
        return reverse_lazy('workout_detail', kwargs={'workout_id': self.object.workout.id})

# Felhasználói regisztráció
def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()  # Felhasználó mentése
            login(request, user)  # Automatikusan bejelentkezteti a felhasználót
            return redirect('workout_list')  # Átirányítás az edzések listájára
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

# Bejelentkezés
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)  # Bejelentkezés
            return redirect('workout_list')  # Átirányítás az edzések listájára
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

# Kezdőoldal
def home(request):
    return render(request, 'workouts/home.html')

# Korábbi edzések listája
def past_workouts(request):
    workouts = Workout.objects.all()  # Az összes edzés lekérdezése
    return render(request, 'workouts/past_workouts.html', {'workouts': workouts})

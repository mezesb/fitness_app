from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic.edit import UpdateView, DeleteView
from .models import Workout, Exercise
from .forms import WorkoutForm

# Edzések listázása
def workout_list(request):
    workouts = Workout.objects.all()  # Az összes edzés lekérdezése
    return render(request, 'workouts/workout_list.html', {'workouts': workouts})

# Új edzés hozzáadása
def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)  # Form adatok kezelése
        if form.is_valid():
            form.save()  # Form mentése az adatbázisba
            return redirect('workout_list')  # Átirányítás az edzések listájára
    else:
        form = WorkoutForm()  # Üres form megjelenítése
    return render(request, 'workouts/add_workout.html', {'form': form})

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
    fields = ['name', 'description']  # Felhasznált mezők a formon
    template_name = 'workouts/update_exercise.html'
    success_url = reverse_lazy('workout_list')

# Gyakorlat törlése
class ExerciseDeleteView(DeleteView):
    model = Exercise
    template_name = 'workouts/confirm_delete.html'
    success_url = reverse_lazy('workout_list')

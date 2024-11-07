from django.urls import path
from . import views

urlpatterns = [
    path('', views.workout_list, name='workout_list'),  # Edzések listázása
    path('add/', views.add_workout, name='add_workout'),  # Új edzés hozzáadása

    # Szerkesztés és törlés URL-ek az edzésekhez
    path('workout/<int:pk>/edit/', views.WorkoutUpdateView.as_view(), name='workout_edit'),
    path('workout/<int:pk>/delete/', views.WorkoutDeleteView.as_view(), name='workout_delete'),

    # Szerkesztés és törlés URL-ek a gyakorlatokhoz
    path('exercise/<int:pk>/edit/', views.ExerciseUpdateView.as_view(), name='exercise_edit'),
    path('exercise/<int:pk>/delete/', views.ExerciseDeleteView.as_view(), name='exercise_delete'),
]

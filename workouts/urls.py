from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.home, name='home'),  # Kezdőoldal
    # Edzések URL-ek
    path('workouts/', views.workout_list, name='workout_list'),  # Edzések listázása
    path('workouts/add/', views.add_workout, name='add_workout'),  # Új edzés hozzáadása
    path('workouts/<int:workout_id>/', views.workout_detail, name='workout_detail'),  # Edzés részletei
    path('workouts/past/', views.past_workouts, name='past_workouts'),  # Korábbi edzések listázása

    # Edzések szerkesztése és törlése
    path('workouts/<int:pk>/edit/', views.WorkoutUpdateView.as_view(), name='update_workout'),  # Edzés szerkesztése
    path('workouts/<int:pk>/delete/', views.WorkoutDeleteView.as_view(), name='workout_delete'),  # Edzés törlése

    # Gyakorlatok szerkesztése és törlése
    path('exercises/<int:pk>/edit/', views.ExerciseUpdateView.as_view(), name='exercise_edit'),  # Gyakorlat szerkesztése
    path('exercises/<int:pk>/delete/', views.ExerciseDeleteView.as_view(), name='exercise_delete'),  # Gyakorlat törlése

    # Felhasználói regisztrációs és bejelentkezési URL-ek
    path('signup/', views.signup, name='signup'),  # Regisztrációs oldal
    path('login/', auth_views.LoginView.as_view(), name='login'),  # Bejelentkezési oldal
    path('logout/', LogoutView.as_view(), name='logout'),  # Kijelentkezési URL
]

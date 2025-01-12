from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'workouts'

urlpatterns = [
    path('', views.home, name='home'),
    path('workouts/', views.workout_list, name='workout_list'),
    path('workouts/add/', views.add_workout, name='add_workout'),
    path('workouts/<int:workout_id>/', views.workout_detail, name='workout_detail'),
    path('workouts/<int:pk>/update/', views.WorkoutUpdateView.as_view(), name='update_workout'),
    path('workouts/<int:pk>/delete/', views.WorkoutDeleteView.as_view(), name='delete_workout'),
    path('exercises/<int:pk>/update/', views.ExerciseUpdateView.as_view(), name='update_exercise'),
    path('exercises/<int:pk>/delete/', views.ExerciseDeleteView.as_view(), name='delete_exercise'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),

]

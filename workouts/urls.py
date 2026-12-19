from django.urls import path
from . import views

app_name = "workouts"

urlpatterns = [
    path('', views.home, name='welcome_page'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),   # ← EZ KELL

    path('homepage/', views.homepage, name='homepage'),

    path('new_workout/', views.add_workout, name='new_workout'),
    path('add_exercise/<int:workout_id>/', views.add_exercise, name='add_exercise'),
    path('my_workouts/', views.my_workouts, name='my_workouts'),
    path('workout/<int:workout_id>/', views.workout_detail, name='workout_detail'),

    path('edit_exercises/<int:workout_id>/', views.edit_exercises, name='edit_exercises'),
    path('template_edit_exercises/<int:workout_id>/', views.template_edit_exercises, name='template_edit_exercises'),
    path('edit_template_edit_exercises/<int:workout_id>/', views.edit_template_edit_exercises, name='edit_template_edit_exercises'),

    path('delete_workout/<int:pk>/', views.delete_workout, name='delete_workout'),
    path('delete_exercise/<int:exercise_id>/', views.delete_exercise, name='delete_exercise'),
]
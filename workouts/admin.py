from django.contrib import admin
from .models import Workout, Exercise, ExerciseTemplate

@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['template', 'workout', 'intensity']
    list_filter = ['intensity', 'workout']

@admin.register(ExerciseTemplate)
class ExerciseTemplateAdmin(admin.ModelAdmin):
    list_display = ['name']

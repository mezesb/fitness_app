from django.contrib import admin
from .models import Workout, Exercise, ExerciseSet, ExerciseTemplate, WorkoutTemplate, WorkoutTemplateExercise

@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at', 'user']
    search_fields = ['name', 'user__username']
    list_filter = ['created_at', 'user']

@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['template', 'workout']
    list_filter = ['workout', 'template']
    search_fields = ['template__name']

@admin.register(ExerciseSet)
class ExerciseSetAdmin(admin.ModelAdmin):
    list_display = ['exercise', 'set_number', 'repetitions', 'weight', 'intensity']
    list_filter = ['exercise__workout', 'intensity']
    search_fields = ['exercise__template__name']
    readonly_fields = ['set_number']

@admin.register(ExerciseTemplate)
class ExerciseTemplateAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

class WorkoutTemplateExerciseInline(admin.TabularInline):
    model = WorkoutTemplateExercise
    extra = 1

@admin.register(WorkoutTemplate)
class WorkoutTemplateAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
    inlines = [WorkoutTemplateExerciseInline]

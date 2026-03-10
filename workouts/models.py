from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now

class Workout(models.Model):
    name = models.CharField(max_length=100, verbose_name="Edzés neve")
    notes = models.TextField(blank=True, null=True, verbose_name="Megjegyzés az edzéshez")
    created_at = models.DateTimeField(default=now, verbose_name="Edzés létrehozásának dátuma") 
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workouts', verbose_name="Felhasználó")
    workout_template = models.ForeignKey(  # 🔹 Hozzáadva a sablon kapcsolata
        "WorkoutTemplate", on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Edzéssablon"
    )

    def is_template_based(self):
        """Ellenőrzi, hogy az edzés egy sablon alapján lett-e létrehozva."""
        return self.workout_template is not None  # 🔹 Most már nem fog hibát dobni!

    class Meta:
        verbose_name = "Edzés"
        verbose_name_plural = "Edzések"
    
    def __str__(self):
        return self.name

class ExerciseTemplate(models.Model):
    name = models.CharField(max_length=100, verbose_name="Gyakorlat neve")

    class Meta:
        verbose_name = "Gyakorlat sablon"
        verbose_name_plural = "Gyakorlat sablonok"
    
    def __str__(self):
        return self.name

class WorkoutTemplate(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Edzésterv neve")
    exercises = models.ManyToManyField(ExerciseTemplate, through="WorkoutTemplateExercise", verbose_name="Gyakorlatok")

    class Meta:
        verbose_name = "Edzésterv"
        verbose_name_plural = "Edzéstervek"
    
    def __str__(self):
        return self.name

class WorkoutTemplateExercise(models.Model):
    workout_template = models.ForeignKey(WorkoutTemplate, on_delete=models.CASCADE, verbose_name="Edzésterv")
    exercise = models.ForeignKey(ExerciseTemplate, on_delete=models.CASCADE, verbose_name="Gyakorlat")
    repetitions = models.PositiveIntegerField(verbose_name="Ismétlések száma")
    sets = models.PositiveIntegerField(verbose_name="Sorozatok száma")

    class Meta:
        verbose_name = "Edzésterv gyakorlat"
        verbose_name_plural = "Edzésterv gyakorlatok"

class Exercise(models.Model):
    workout = models.ForeignKey(Workout, related_name='exercises', on_delete=models.CASCADE, verbose_name="Edzés")
    template = models.ForeignKey(ExerciseTemplate, on_delete=models.CASCADE, verbose_name="Gyakorlat típusa")

    class Meta:
        verbose_name = "Gyakorlat"
        verbose_name_plural = "Gyakorlatok"
    
    def __str__(self):
        return f"{self.template.name} ({self.workout.name})"

class ExerciseSet(models.Model):
    exercise = models.ForeignKey(Exercise, related_name="sets", on_delete=models.CASCADE, verbose_name="Gyakorlat")
    set_number = models.PositiveIntegerField(verbose_name="Sorozat száma")
    repetitions = models.PositiveIntegerField(verbose_name="Ismétlések száma")
    weight = models.FloatField(blank=True, null=True, verbose_name="Súly (kg)")
    
    intensity_choices = [
        ('warmup', 'Bemelegítés'),
        ('light', 'Gyenge'),
        ('medium', 'Közepes'),
        ('hard', 'Nehéz'),
        ('pr', 'Csúcsteljesítmény'),
    ]
    intensity = models.CharField(max_length=10, choices=intensity_choices, verbose_name="Intenzitás")

    class Meta:
        verbose_name = "Sorozat"
        verbose_name_plural = "Sorozatok"
    
    def __str__(self):
        return f"{self.exercise.template.name} - {self.set_number}. sorozat"

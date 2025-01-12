from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now

class Workout(models.Model):
    name = models.CharField(max_length=100)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(default=now) 

    def __str__(self):
        return self.name

class ExerciseTemplate(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Exercise(models.Model):
    workout = models.ForeignKey(Workout, related_name='exercises', on_delete=models.CASCADE)
    template = models.ForeignKey(ExerciseTemplate, on_delete=models.CASCADE)
    repetitions = models.PositiveIntegerField()
    sets = models.PositiveIntegerField()
    intensity_choices = [
        ('warmup', 'Bemelegítés'),
        ('light', 'Gyenge'),
        ('medium', 'Közepes'),
        ('hard', 'Nehéz'),
        ('pr', 'PR'),
    ]
    intensity = models.CharField(max_length=10, choices=intensity_choices)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.template.name} ({self.repetitions}x{self.sets})"

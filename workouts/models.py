from django.db import models

class Exercise(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Workout(models.Model):
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)
    repetitions = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    duration = models.IntegerField()  # Időtartam percben
    intensity = models.CharField(max_length=50)  # Pl. "low", "medium", "high"
    notes = models.TextField(blank=True)  # Opciósan kitölthető

    def __str__(self):
        return f"{self.exercise.name} - {self.date}"

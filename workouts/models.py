from django.db import models

# Edzéseket reprezentáló modell
class Workout(models.Model):
    name = models.CharField(max_length=200, verbose_name="Edzés neve")  # Az edzés neve
    date = models.DateField(auto_now_add=True, verbose_name="Dátum")  # Automatikus dátum az edzés létrehozásakor
    duration = models.PositiveIntegerField(verbose_name="Időtartam (perc)")  # Az edzés teljes időtartama
    notes = models.TextField(blank=True, null=True, verbose_name="Jegyzetek")  # Opcionális jegyzet

    def __str__(self):
        return f"{self.name} ({self.date})"

# Egy edzéshez tartozó gyakorlatok modellje
class Exercise(models.Model):
    workout = models.ForeignKey(Workout, related_name='exercises', on_delete=models.CASCADE, verbose_name="Edzés")
    name = models.CharField(max_length=200, verbose_name="Gyakorlat neve")
    repetitions = models.PositiveIntegerField(default=10, verbose_name="Ismétlések száma")  # Alapértelmezett érték 10
    intensity = models.CharField(max_length=50, default="Közepes", verbose_name="Intenzitás")  # Alapértelmezett érték "Közepes"
    notes = models.TextField(blank=True, null=True, verbose_name="Jegyzetek")


    def __str__(self):
        return f"{self.name} ({self.workout.name})"

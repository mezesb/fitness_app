from django import forms
from .models import Workout

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['exercise', 'repetitions', 'duration', 'intensity', 'notes']  # A mezők, amelyeket a form megjelenít

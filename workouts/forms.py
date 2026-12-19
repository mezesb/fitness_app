from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from .models import Workout, Exercise, ExerciseSet, WorkoutTemplate


class WorkoutForm(forms.ModelForm):
    created_at = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label=_("Dátum"),
        required=False
    )
    workout_template = forms.ModelChoiceField(
        queryset=WorkoutTemplate.objects.all(),
        required=False,
        empty_label=_("Válassz sablont (vagy hagyd üresen az egyedi edzéshez)"),
        label=_("Edzéssablon"),
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = Workout
        fields = ['name', 'notes', 'created_at']
        labels = {
            'name': _("Edzés neve"),
            'notes': _("Megjegyzések"),
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'pl. Hátizom nap'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Opcionális megjegyzés...'}),
        }


class ExerciseForm(forms.ModelForm):
    repetitions = forms.IntegerField(
        label=_("Ismétlések száma"),
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    sets = forms.IntegerField(
        label=_("Sorozatok száma"),
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Exercise
        fields = ['template', 'repetitions', 'sets']
        labels = {
            'template': _("Gyakorlat típusa"),
        }
        widgets = {
            'template': forms.Select(attrs={'class': 'form-select'}),
        }


class ExerciseSetForm(forms.ModelForm):
    class Meta:
        model = ExerciseSet
        fields = ['set_number', 'repetitions', 'weight', 'intensity']
        labels = {
            'set_number': _("Sorozat száma"),
            'repetitions': _("Ismétlések száma"),
            'weight': _("Súly (kg)"),
            'intensity': _("Intenzitás"),
        }
        widgets = {
            'set_number':   forms.NumberInput(attrs={'class': 'form-control'}),
            'repetitions':  forms.NumberInput(attrs={'class': 'form-control'}),
            'weight':       forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
            'intensity':    forms.Select(attrs={'class': 'form-select'}),
        }


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label=_("Email cím"),
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'pelda@email.com'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': _("Felhasználónév"),
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'pl. sportos_bence'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Jelszó mezők stílusa
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
        self.fields['password1'].label = _("Jelszó")
        self.fields['password2'].label = _("Jelszó megerősítése")
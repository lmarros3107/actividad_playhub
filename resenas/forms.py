from django import forms
from .models import Resena

class ResenaForm(forms.ModelForm):
    class Meta:
        model = Resena
        fields = ['juego_titulo', 'puntuacion', 'comentario']
    def clean_puntuacion(self):
        puntuacion = self.cleaned_data["puntuacion"]
        if puntuacion < 1 or puntuacion > 10:
            raise forms.ValidationError("La puntuación debe estar entre 1 y 10.")
        return puntuacion
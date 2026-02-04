from django import forms
from .models import Juego

class JuegoForm(forms.ModelForm):
    class Meta:
        model = Juego
        fields = ['titulo', 'plataforma','precio','fecha_lanzamiento']
        widgets = {
            'fecha_lanzamiento': forms.DateInput(attrs={'type': 'date'}),
            'precio': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
            'titulo': forms.TextInput(attrs={'placeholder': 'Ingrese el título del juego'}),
            'plataforma': forms.Select(
                attrs={'placeholder': 'Seleccione la plataforma del juego'}
            ),
            'categorias': forms.SelectMultiple(
                attrs={'placeholder': 'Seleccione las categorías del juego'}
            ),
        }
    def clean_precio(self):
        precio = self.cleaned_data['precio']
        if precio < 0:
            raise forms.ValidationError("El precio no puede ser menor a 0.")
        return precio
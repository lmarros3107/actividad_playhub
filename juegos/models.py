from django.db import models
from django.core.validators import MinValueValidator, ValidationError

PLATAFORMAS = [
    ('PC', 'PC'),
    ('PS5', 'PlayStation 5'),
    ('XBOX', 'Xbox Series X'),
    ('SWITCH', 'Nintendo Switch')
]

class Juego(models.Model):
    """
    Modelo para representar un juego del catálogo
    """
    titulo = models.CharField(max_length=100, verbose_name="Título")
    plataforma = models.CharField(choices=PLATAFORMAS, max_length=10, verbose_name="Plataforma")
    precio = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0.01)], verbose_name="Precio")
    fecha_lanzamiento = models.DateField(verbose_name='Fecha de Lanzamiento')

    class Meta:
        verbose_name = "Juego"
        verbose_name_plural = "Juegos"
        ordering = ['-fecha_lanzamiento']

    def __str__(self):
        return f"{self.titulo} ({self.plataforma})"

    def clean(self):
        if self.precio is not None and self.precio <= 0.00:
            raise ValidationError({'precio': 'El precio debe ser mayor que 0.'})
        super().clean()

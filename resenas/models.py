from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, MinLengthValidator, MaxLengthValidator

# Create your models here.

class Resena(models.Model):
    juego_titulo = models.ForeignKey('juegos.Juego', on_delete=models.CASCADE, related_name='resenas' ,verbose_name="Juego", usuario = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='resenas_usuario', verbose_name="Usuario"))
    usuario_username = models.CharField(max_length=150, verbose_name="Usuario")
    puntuacion = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], verbose_name="Puntuación")
    comentario = models.TextField(validators=[MinLengthValidator(1), MaxLengthValidator(500)], verbose_name="Comentario")
    fecha = models.DateField(auto_now_add=True, verbose_name="Fecha de la Reseña")

    def __str__(self):
        return f"Reseña de {self.usuario_username} para {self.juego_titulo}"
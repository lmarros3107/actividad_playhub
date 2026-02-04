from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator, MinLengthValidator, MaxLengthValidator

# Create your models here.

class Resena(models.Model):
    juego_titulo = models.ForeignKey('juegos.Juego', on_delete=models.CASCADE, related_name='resenas' ,verbose_name="Juego")
    usuario_username = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Usuario", related_name='resenas')
    puntuacion = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], verbose_name="Puntuación")
    comentario = models.TextField(validators=[MinLengthValidator(1), MaxLengthValidator(500)], verbose_name="Comentario")
    fecha = models.DateField(auto_now_add=True, verbose_name="Fecha de la Reseña")

    class Meta:
        verbose_name = "Reseña"
        verbose_name_plural = "Reseñas"
        ordering = ['-fecha']
        unique_together = (('usuario_username', 'juego_titulo'),)

    def __str__(self):
        return f"Reseña de {self.usuario_username} para {self.juego_titulo}"

    def clean(self):
        if self.puntuacion is not None:
            if self.puntuacion < 1 or self.puntuacion > 10:
                raise ValidationError({'puntuacion': 'La puntuación debe estar entre 1 y 10.'})
        if self.comentario is not None:
            if len(self.comentario) < 1 or len(self.comentario) > 500:
                raise ValidationError({'comentario': 'El comentario debe tener entre 1 y 500 caracteres.'})
        super().clean()

class PerfilUsuario(models.Model):
    """
    Modelo para representar el perfil de un usuario
    """
    PLATAFORMAS_CHOICES = [
        ('PC', 'PC'),
        ('PS5', 'PlayStation 5'),
        ('XBOX', 'Xbox Series X'),
        ('SWITCH', 'Nintendo Switch'),
        ('Multiples', 'Múltiples Plataformas')
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Usuario", related_name='perfil')
    bio = models.TextField(max_length=500, verbose_name="Biografía", blank=True, help_text="Este es un perfil de usuario, cuentanos sobre ti y tus gustos en juegos.")
    plataforma = models.CharField(default='PC', max_length=20, verbose_name="Plataforma Favorita", blank=True, choices=PLATAFORMAS_CHOICES)
    avatar_url = models.URLField(verbose_name="Avatar Url", blank=True, null=True, help_text='URL de la imagen de avatar del usuario.')
    class Meta:
        verbose_name = "Perfil de Usuario"
        verbose_name_plural = "Perfiles de Usuario"

    def __str__(self):
        return f"Perfil de {self.user.username}"

from django.contrib import admin
from django.contrib.auth.models import User
from resenas.models import Resena, PerfilUsuario
# Register your models here.

@admin.register(Resena)
class ResenaAdmin(admin.ModelAdmin):
    """
    Admin para el modelo Resena
    """
    list_display = ('get_juego','get_usuario','puntuacion', 'fecha')
    search_fields = ('comentario',)
    list_filter = ('puntuacion', 'fecha')
    ordering = ('-fecha',)
    readonly_fields = ('fecha',)

    fieldsets = [
        ('Relaciones', {
            'fields': ('juego_titulo', 'usuario_username')
        }),
        ('Valoración', {
            'fields': ('puntuacion', 'comentario')
        }),
        ('Metadatos', {
            'fields': ('fecha',)
        }),
    ]

    def get_juego(self, obj):
        """
        Obtiene el título del juego relacionado con la reseña
        """
        return obj.juego_titulo.titulo
    get_juego.short_description = 'Juego'
    get_juego.admin_order_field = 'juego'

    def get_usuario(self, obj):
        """
        Obtiene el nombre de usuario del autor de la reseña
        """
        return obj.usuario_username.username
    get_usuario.short_description = 'Usuario'
    get_usuario.admin_order_field = 'usuario_username'

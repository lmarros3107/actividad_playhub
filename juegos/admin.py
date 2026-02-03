from django.contrib import admin
from juegos.models import Juego

# Register your models here.
@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'plataforma', 'precio', 'fecha_lanzamiento')
    search_fields = ('titulo', 'plataforma')
    list_filter = ('plataforma','fecha_lanzamiento')
    ordering = ('-titulo',)
    fieldsets = [
        ('Información del Juego', {
            'fields': ('titulo', 'plataforma')
        }),
        ('Detalles Adicionales', {
            'fields': ('precio', 'fecha_lanzamiento')
        })
    ]
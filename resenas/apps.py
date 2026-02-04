from django.apps import AppConfig


class ReseñasConfig(AppConfig):
    name = 'resenas'

    def ready(self):
        import resenas.signals
        # Importar señales para crear perfiles automáticamente

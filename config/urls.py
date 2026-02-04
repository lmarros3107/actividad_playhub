from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/juegos/',permanent=True)),
    path('juegos/', include('juegos.urls')),
    path('resenas/', include('resenas.urls')),
]

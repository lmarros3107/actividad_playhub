from django.urls import path
from . import views

app_name = 'juegos'

urlpatterns = [
    path('details/<int:pk>/', views.JuegoDetailView.as_view(), name='juego_details'),
    path('', views.JuegoListView.as_view(), name='juego_list'),
    path('create/', views.JuegoCreateView.as_view(), name='juego_create'),
    path('update/<int:pk>/', views.JuegoUpdateView.as_view(), name='juego_update'),
    path('delete/<int:pk>/', views.JuegoDeleteView.as_view(), name='juego_delete'),
]

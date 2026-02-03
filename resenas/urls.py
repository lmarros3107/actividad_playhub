from django.urls import path
from . import views

app_name = 'resenas'

urlpatterns = [
    path('', views.ResenaListView.as_view(), name='resena_list'),
    path('<int:pk>/', views.ResenaDetailView.as_view(), name='resena_details'),
    path('create/', views.ResenaCreateView.as_view(), name='resena_create'),
    path('update/<int:pk>/', views.ResenaUpdateView.as_view(), name='resena_update'),
    path('delete/<int:pk>/', views.ResenaDeleteView.as_view(), name='resena_delete'),
]





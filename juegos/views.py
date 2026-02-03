from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import DetailView, CreateView, UpdateView, DeleteView, ListView
from .forms import JuegoForm
from .models import Juego

# Create your views here.

class JuegoListView(ListView):
    """
    Vista para listar todos los juegos en el catálogo
    """
    model = Juego
    template_name = 'juegos/juego_list.html'
    context_object_name = 'juegos'
    ordering = ['fecha_lanzamiento']
    paginate_by = 10

class JuegoDetailView(DetailView):
    model = Juego
    template_name = 'juegos/juego_details.html'
    context_object_name = 'juego'

class JuegoCreateView(CreateView):
    model = Juego
    form_class = JuegoForm
    template_name = 'juegos/juego_form.html'
    success_url = reverse_lazy('juegos:juego_list')
    def form_valid(self, form):
        messages.success(self.request, "El juego ha sido creado exitosamente.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['accion'] = 'crear'
        return context

class JuegoUpdateView(UpdateView):
    model = Juego
    form_class = JuegoForm
    template_name = 'juegos/juego_form.html'
    success_url = reverse_lazy('juegos:juego_list')
    def form_valid(self, form):
        messages.success(self.request, "El juego ha sido actualizado exitosamente.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['accion'] = 'actualizar'
        return context

class JuegoDeleteView(DeleteView):
    model = Juego
    template_name = 'juegos/juego_confirm_delete.html'
    success_url = reverse_lazy('juegos:juego_list')
    def delete(self, request, *args, **kwargs):
        messages.success(request, "El juego ha sido eliminado exitosamente.")
        return super().delete(request, *args, **kwargs)




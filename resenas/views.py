from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import DetailView, CreateView, UpdateView, DeleteView, ListView
from .forms import ResenaForm
from .models import Resena

class ResenaListView(LoginRequiredMixin,ListView):
    model = Resena
    template_name = 'resenas/resena_list.html'
    context_object_name = 'resenas'
    ordering = ['-fecha']
    paginate_by = 5

class ResenaDetailView(LoginRequiredMixin,DetailView):
    model = Resena
    template_name = 'resenas/resena_details.html'
    context_object_name = 'resena'

class ResenaCreateView(LoginRequiredMixin,CreateView):
    model = Resena
    form_class = ResenaForm
    template_name = 'resenas/resena_form.html'
    success_url = reverse_lazy('resenas:resena_list')
    def form_valid(self, form):
        form.instance.usuario_username = self.request.user.username
        messages.success(self.request, "Reseña creada exitosamente")
        return super().form_valid(form)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['accion'] = 'crear'
        return context

class ResenaUpdateView(LoginRequiredMixin,UpdateView):
    model = Resena
    form_class = ResenaForm
    template_name = 'resenas/resena_form.html'
    success_url = reverse_lazy('resenas:resena_list')
    def form_valid(self, form):
        messages.success(self.request, "Reseña actualizada exitosamente")
        return super().form_valid(form)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['accion'] = 'actualizar'
        return context

class ResenaDeleteView(LoginRequiredMixin,DeleteView):
    model = Resena
    template_name = 'resenas/resena_delete.html'
    success_url = reverse_lazy('resenas:resena_list')
    def delete(self, request, *args, **kwargs):
        messages.success(request, "Reseña eliminada exitosamente")
        return super().delete(request, *args, **kwargs)

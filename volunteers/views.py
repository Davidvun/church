from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Volunteer
from .forms import VolunteerForm

class VolunteerListView(LoginRequiredMixin, ListView):
    model = Volunteer
    template_name = 'volunteers/list.html'
    context_object_name = 'volunteers'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(user__first_name__icontains=search) |
                Q(user__last_name__icontains=search) |
                Q(user__email__icontains=search) |
                Q(skills__icontains=search)
            )
        return queryset

class VolunteerDetailView(LoginRequiredMixin, DetailView):
    model = Volunteer
    template_name = 'volunteers/detail.html'
    context_object_name = 'volunteer'

class VolunteerCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Volunteer
    form_class = VolunteerForm
    template_name = 'volunteers/form.html'
    success_url = reverse_lazy('volunteers:list')
    
    def test_func(self):
        return self.request.user.can_manage_volunteers()

class VolunteerUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Volunteer
    form_class = VolunteerForm
    template_name = 'volunteers/form.html'
    success_url = reverse_lazy('volunteers:list')
    
    def test_func(self):
        return self.request.user.can_manage_volunteers()

class VolunteerDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Volunteer
    template_name = 'volunteers/confirm_delete.html'
    success_url = reverse_lazy('volunteers:list')
    
    def test_func(self):
        return self.request.user.can_manage_volunteers()

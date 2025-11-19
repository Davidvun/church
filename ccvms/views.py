from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from volunteers.models import Volunteer
from ministries.models import Ministry
from events.models import Event
from attendance.models import Attendance

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_volunteers'] = Volunteer.objects.filter(is_active=True).count()
        context['total_ministries'] = Ministry.objects.filter(is_active=True).count()
        context['total_events'] = Event.objects.filter(is_active=True).count()
        context['total_attendance'] = Attendance.objects.count()
        return context

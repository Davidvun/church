from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Attendance

class AttendanceListView(LoginRequiredMixin, ListView):
    model = Attendance
    template_name = 'attendance/list.html'
    context_object_name = 'attendance_records'
    paginate_by = 20

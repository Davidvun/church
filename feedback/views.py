from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import VolunteerEvaluation

class FeedbackListView(LoginRequiredMixin, ListView):
    model = VolunteerEvaluation
    template_name = 'feedback/list.html'
    context_object_name = 'evaluations'
    paginate_by = 20

from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('administrator', 'Administrator'),
        ('priest', 'Priest'),
        ('coordinator', 'Coordinator'),
        ('volunteer', 'Volunteer'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='volunteer')
    phone = models.CharField(max_length=20, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
    
    def is_administrator(self):
        return self.role == 'administrator'
    
    def is_priest(self):
        return self.role == 'priest'
    
    def is_coordinator(self):
        return self.role == 'coordinator'
    
    def is_volunteer_user(self):
        return self.role == 'volunteer'
    
    def can_manage_volunteers(self):
        return self.role in ['administrator', 'coordinator']
    
    def can_view_reports(self):
        return self.role in ['administrator', 'priest', 'coordinator']

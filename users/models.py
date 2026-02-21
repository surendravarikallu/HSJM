from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('STUDENT', 'Student'),
        ('CLIENT', 'Client'),
        ('ADMIN', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='CLIENT')

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"



class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    college_email = models.EmailField(unique=True, null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    skills = models.TextField(blank=True, help_text="Comma separated skills")
    portfolio_url = models.URLField(blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True, help_text="Upload your resume (PDF/DOCX)")
    bio = models.TextField(blank=True, null=True)
    trust_score = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Student Profile: {self.user.username}"

class ClientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='client_profile')
    company_name = models.CharField(max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"Client Profile: {self.user.username}"

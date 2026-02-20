from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, StudentProfile, ClientProfile

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.role == 'STUDENT':
            StudentProfile.objects.create(user=instance)
        elif instance.role == 'CLIENT':
            ClientProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if instance.role == 'STUDENT':
        if not hasattr(instance, 'student_profile'):
            StudentProfile.objects.create(user=instance)
        instance.student_profile.save()
    elif instance.role == 'CLIENT':
        if not hasattr(instance, 'client_profile'):
            ClientProfile.objects.create(user=instance)
        instance.client_profile.save()

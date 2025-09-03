from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import User, StudentProfile, InstructorProfile

@receiver(post_save, sender=User)
def create_role_profile(sender, instance, created, **kwargs):
    if not created:
        return
    if instance.role == User.ROLE_STUDENT:
        StudentProfile.objects.get_or_create(user=instance)
    elif instance.role == User.ROLE_INSTRUCTOR:
        InstructorProfile.objects.get_or_create(user=instance)

# Optional: ensure a profile exists if role changes later (basic guard)
@receiver(post_save, sender=User)
def ensure_profile_exists(sender, instance, created, **kwargs):
    if created:
        return
    if instance.role == User.ROLE_STUDENT and not hasattr(instance, 'student_profile'):
        StudentProfile.objects.get_or_create(user=instance)
    if instance.role == User.ROLE_INSTRUCTOR and not hasattr(instance, 'instructor_profile'):
        InstructorProfile.objects.get_or_create(user=instance)

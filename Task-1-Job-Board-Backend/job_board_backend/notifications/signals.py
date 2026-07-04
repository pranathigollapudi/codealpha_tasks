from django.db.models.signals import post_save
from django.dispatch import receiver
from applications.models import JobApplication
from .models import Notification

@receiver(post_save, sender=JobApplication)
def create_application_notification(sender, instance, created, **kwargs):
    if created:
        employer = instance.job.employer
        candidate_name = instance.candidate.full_name
        job_title = instance.job.title
        message = f"Candidate {candidate_name} has applied for your job listing: '{job_title}'."
        
        Notification.objects.create(
            employer=employer,
            application=instance,
            message=message
        )

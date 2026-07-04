from django.db import models
from candidates.models import CandidateProfile
from jobs.models import JobListing
from resumes.models import Resume

class JobApplication(models.Model):
    class ApplicationStatus(models.TextChoices):
        APPLIED = 'Applied', 'Applied'
        UNDER_REVIEW = 'Under Review', 'Under Review'
        SHORTLISTED = 'Shortlisted', 'Shortlisted'
        INTERVIEW = 'Interview', 'Interview'
        REJECTED = 'Rejected', 'Rejected'
        SELECTED = 'Selected', 'Selected'

    candidate = models.ForeignKey(
        CandidateProfile,
        on_delete=models.CASCADE,
        related_name='applications'
    )
    job = models.ForeignKey(
        JobListing,
        on_delete=models.CASCADE,
        related_name='applications'
    )
    resume = models.ForeignKey(
        Resume,
        on_delete=models.SET_NULL,
        null=True,
        related_name='applications'
    )
    cover_letter = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=ApplicationStatus.choices,
        default=ApplicationStatus.APPLIED
    )
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-applied_at']
        constraints = [
            models.UniqueConstraint(
                fields=['candidate', 'job'],
                name='unique_candidate_job_application'
            )
        ]

    def __str__(self):
        return f"{self.candidate.full_name} application for {self.job.title}"

import os
from django.db import models
from django.core.exceptions import ValidationError

def validate_resume_extension(value):
    ext = os.path.splitext(value.name)[1].lower()
    valid_extensions = ['.pdf', '.doc', '.docx']
    if ext not in valid_extensions:
        raise ValidationError("Unsupported file extension. Only PDF, DOC, and DOCX are allowed.")

def resume_upload_path(instance, filename):
    return f"resumes/candidate_{instance.candidate.user.id}/{filename}"

class Resume(models.Model):
    candidate = models.ForeignKey(
        'candidates.CandidateProfile',
        on_delete=models.CASCADE,
        related_name='resumes',
        unique=True
    )
    resume_file = models.FileField(
        upload_to=resume_upload_path,
        validators=[validate_resume_extension]
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resume of {self.candidate.full_name}"

from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    class Role(models.TextChoices):
        EMPLOYER = 'EMPLOYER', 'Employer'
        CANDIDATE = 'CANDIDATE', 'Candidate'
        ADMIN = 'ADMIN', 'Admin'

    role = models.CharField(
        max_length=15,
        choices=Role.choices,
        default=Role.CANDIDATE
    )

    def is_employer(self):
        return self.role == self.Role.EMPLOYER

    def is_candidate(self):
        return self.role == self.Role.CANDIDATE

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

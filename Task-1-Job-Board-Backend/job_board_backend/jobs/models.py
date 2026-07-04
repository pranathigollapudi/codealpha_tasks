from django.db import models
from employers.models import EmployerProfile

class JobListing(models.Model):
    class EmploymentType(models.TextChoices):
        FULL_TIME = 'Full Time', 'Full Time'
        PART_TIME = 'Part Time', 'Part Time'
        INTERNSHIP = 'Internship', 'Internship'
        CONTRACT = 'Contract', 'Contract'
        REMOTE = 'Remote', 'Remote'

    employer = models.ForeignKey(
        EmployerProfile,
        on_delete=models.CASCADE,
        related_name='jobs'
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    requirements = models.TextField()
    salary = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    employment_type = models.CharField(
        max_length=20,
        choices=EmploymentType.choices,
        default=EmploymentType.FULL_TIME
    )
    experience_required = models.PositiveIntegerField(
        help_text="Required experience in years."
    )
    location = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    deadline = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} at {self.employer.company_name}"

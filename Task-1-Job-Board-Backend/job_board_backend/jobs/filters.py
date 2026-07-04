import django_filters
from django.db import models
from .models import JobListing

class JobListingFilter(django_filters.FilterSet):
    keyword = django_filters.CharFilter(method='filter_keyword', label='Search by title, description, or company')
    location = django_filters.CharFilter(field_name='location', lookup_expr='icontains')
    salary_min = django_filters.NumberFilter(field_name='salary', lookup_expr='gte', label='Minimum Salary')
    salary_max = django_filters.NumberFilter(field_name='salary', lookup_expr='lte', label='Maximum Salary')
    experience = django_filters.NumberFilter(field_name='experience_required', lookup_expr='lte', label='Max Experience Required (Years)')
    employment_type = django_filters.ChoiceFilter(field_name='employment_type', choices=JobListing.EmploymentType.choices)
    category = django_filters.CharFilter(field_name='category', lookup_expr='icontains')
    latest = django_filters.BooleanFilter(method='filter_latest', label='Show latest jobs only')

    class Meta:
        model = JobListing
        fields = ['location', 'employment_type', 'category']

    def filter_keyword(self, queryset, name, value):
        return queryset.filter(
            models.Q(title__icontains=value) |
            models.Q(description__icontains=value) |
            models.Q(employer__company_name__icontains=value)
        )

    def filter_latest(self, queryset, name, value):
        if value:
            return queryset.order_by('-created_at')
        return queryset

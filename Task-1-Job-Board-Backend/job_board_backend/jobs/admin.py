from django.contrib import admin
from .models import JobListing

@admin.register(JobListing)
class JobListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'employer', 'employment_type', 'salary', 'experience_required', 'deadline', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'employer__company_name', 'location', 'category')
    list_filter = ('employment_type', 'is_active', 'category', 'created_at', 'deadline')
    list_editable = ('is_active',)

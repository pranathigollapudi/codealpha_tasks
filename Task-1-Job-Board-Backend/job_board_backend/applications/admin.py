from django.contrib import admin
from .models import JobApplication

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'job', 'status', 'applied_at', 'updated_at')
    search_fields = ('candidate__full_name', 'job__title', 'job__employer__company_name')
    list_filter = ('status', 'applied_at', 'updated_at')
    list_editable = ('status',)

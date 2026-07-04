from django.contrib import admin
from .models import CandidateProfile

@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'user', 'phone', 'location', 'created_at')
    search_fields = ('full_name', 'user__username', 'phone', 'location', 'skills')
    list_filter = ('location', 'created_at')

from django.contrib import admin
from .models import Resume

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'resume_file', 'uploaded_at')
    search_fields = ('candidate__full_name', 'candidate__user__username')
    list_filter = ('uploaded_at',)

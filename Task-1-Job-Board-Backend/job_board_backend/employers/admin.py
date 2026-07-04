from django.contrib import admin
from .models import EmployerProfile

@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'user', 'company_email', 'company_phone', 'location', 'industry', 'created_at')
    search_fields = ('company_name', 'company_email', 'user__username', 'location', 'industry')
    list_filter = ('industry', 'location', 'created_at')

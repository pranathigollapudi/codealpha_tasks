from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('employer', 'application', 'message', 'is_read', 'created_at')
    search_fields = ('employer__company_name', 'message')
    list_filter = ('is_read', 'created_at')
    list_editable = ('is_read',)

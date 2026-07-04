from rest_framework import serializers
from .models import Notification
from applications.serializers import JobApplicationSerializer

class NotificationSerializer(serializers.ModelSerializer):
    application_details = JobApplicationSerializer(source='application', read_only=True)

    class Meta:
        model = Notification
        fields = ('id', 'application', 'application_details', 'message', 'is_read', 'created_at')
        read_only_fields = ('id', 'application', 'message', 'created_at')

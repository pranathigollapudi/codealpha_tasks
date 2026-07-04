from rest_framework import serializers
from .models import EmployerProfile

class EmployerProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = EmployerProfile
        fields = (
            'id', 'username', 'company_name', 'company_email', 
            'company_phone', 'company_description', 'website', 
            'company_logo', 'location', 'industry', 'created_at'
        )
        read_only_fields = ('id', 'created_at')

    def create(self, validated_data):
        # Retrieve user from request context
        user = self.context['request'].user
        if EmployerProfile.objects.filter(user=user).exists():
            raise serializers.ValidationError("An employer profile already exists for this user.")
        return EmployerProfile.objects.create(user=user, **validated_data)

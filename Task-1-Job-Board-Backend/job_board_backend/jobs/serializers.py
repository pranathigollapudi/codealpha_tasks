from rest_framework import serializers
from .models import JobListing
from employers.serializers import EmployerProfileSerializer
from employers.models import EmployerProfile

class JobListingSerializer(serializers.ModelSerializer):
    employer = EmployerProfileSerializer(read_only=True)

    class Meta:
        model = JobListing
        fields = (
            'id', 'employer', 'title', 'description', 'requirements', 
            'salary', 'employment_type', 'experience_required', 'location', 
            'category', 'deadline', 'is_active', 'created_at'
        )
        read_only_fields = ('id', 'created_at', 'employer')

    def create(self, validated_data):
        user = self.context['request'].user
        try:
            employer = user.employer_profile
        except EmployerProfile.DoesNotExist:
            raise serializers.ValidationError("You must create an employer profile before posting a job.")
        
        return JobListing.objects.create(employer=employer, **validated_data)

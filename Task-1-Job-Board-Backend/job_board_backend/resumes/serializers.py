from rest_framework import serializers
from .models import Resume
from candidates.models import CandidateProfile

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ('id', 'resume_file', 'uploaded_at')
        read_only_fields = ('id', 'uploaded_at')

    def create(self, validated_data):
        user = self.context['request'].user
        try:
            candidate = user.candidate_profile
        except CandidateProfile.DoesNotExist:
            raise serializers.ValidationError("You must create a candidate profile before uploading a resume.")
        
        # Implement 'Replace resume' by deleting any pre-existing resume
        existing_resume = Resume.objects.filter(candidate=candidate).first()
        if existing_resume:
            if existing_resume.resume_file:
                existing_resume.resume_file.delete(save=False)
            existing_resume.delete()
            
        return Resume.objects.create(candidate=candidate, **validated_data)

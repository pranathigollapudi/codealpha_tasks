from datetime import date
from rest_framework import serializers
from .models import JobApplication
from jobs.models import JobListing
from resumes.models import Resume
from candidates.models import CandidateProfile
from jobs.serializers import JobListingSerializer
from candidates.serializers import CandidateProfileSerializer
from resumes.serializers import ResumeSerializer

class JobApplicationSerializer(serializers.ModelSerializer):
    job_details = JobListingSerializer(source='job', read_only=True)
    candidate_details = CandidateProfileSerializer(source='candidate', read_only=True)
    resume_details = ResumeSerializer(source='resume', read_only=True)

    class Meta:
        model = JobApplication
        fields = (
            'id', 'job', 'job_details', 'candidate_details', 'resume_details', 
            'resume', 'cover_letter', 'status', 'applied_at', 'updated_at'
        )
        read_only_fields = ('id', 'job', 'candidate', 'resume', 'status', 'applied_at', 'updated_at')

    def validate(self, attrs):
        user = self.context['request'].user
        
        # 1. User role must be Candidate with profile
        try:
            candidate = user.candidate_profile
        except CandidateProfile.DoesNotExist:
            raise serializers.ValidationError("Only candidates with a profile can apply for jobs.")
            
        # 2. Get job from context (passed by View)
        job = self.context.get('job')
        if not job:
            raise serializers.ValidationError("Job context is missing.")
            
        # 3. Check if job is active
        if not job.is_active:
            raise serializers.ValidationError("Cannot apply to an inactive job listing.")
            
        # 4. Check application deadline
        if job.deadline < date.today():
            raise serializers.ValidationError("The application deadline for this job has passed.")
            
        # 5. Check if candidate has a resume
        resume = Resume.objects.filter(candidate=candidate).first()
        if not resume:
            raise serializers.ValidationError("You must upload a resume before you can apply.")
            
        # 6. Check duplicate application
        if JobApplication.objects.filter(candidate=candidate, job=job).exists():
            raise serializers.ValidationError("You have already applied for this job.")
            
        # Add resume and candidate to validated data for creation
        attrs['candidate'] = candidate
        attrs['resume'] = resume
        attrs['job'] = job
        return attrs


class JobApplicationStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobApplication
        fields = ('status',)

    def validate_status(self, value):
        if value not in JobApplication.ApplicationStatus.values:
            raise serializers.ValidationError("Invalid status.")
        return value

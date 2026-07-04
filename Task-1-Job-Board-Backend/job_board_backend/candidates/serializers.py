from rest_framework import serializers
from .models import CandidateProfile

class CandidateProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = CandidateProfile
        fields = (
            'id', 'username', 'full_name', 'phone', 'skills', 
            'experience', 'education', 'location', 'profile_picture', 
            'created_at'
        )
        read_only_fields = ('id', 'created_at')

    def create(self, validated_data):
        user = self.context['request'].user
        if CandidateProfile.objects.filter(user=user).exists():
            raise serializers.ValidationError("A candidate profile already exists for this user.")
        return CandidateProfile.objects.create(user=user, **validated_data)

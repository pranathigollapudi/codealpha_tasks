from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import CandidateProfile

User = get_user_model()

class CandidatesTests(APITestCase):
    def setUp(self):
        self.employer_user = User.objects.create_user(
            username="employer_user",
            email="employer@example.com",
            password="pwd",
            role="EMPLOYER"
        )
        self.candidate_user = User.objects.create_user(
            username="candidate_user",
            email="candidate@example.com",
            password="pwd",
            role="CANDIDATE"
        )
        self.profile_url = reverse('candidate-profile')

    def test_create_candidate_profile_unauthenticated(self):
        response = self.client.post(self.profile_url, {"full_name": "Test Candidate"})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_candidate_profile_as_employer(self):
        self.client.force_authenticate(user=self.employer_user)
        response = self.client.post(self.profile_url, {"full_name": "Test Candidate"})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_candidate_profile_lifecycle(self):
        self.client.force_authenticate(user=self.candidate_user)
        
        # 1. Profile not found originally
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        
        # 2. Create profile
        data = {
            "full_name": "Jane Doe",
            "phone": "987654321",
            "skills": "Python, Django, React",
            "experience": "3 years experience",
            "education": "BS Computer Science",
            "location": "New York"
        }
        response = self.client.post(self.profile_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['full_name'], 'Jane Doe')
        self.assertTrue(CandidateProfile.objects.filter(user=self.candidate_user).exists())

        # 3. Retrieve profile
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['full_name'], 'Jane Doe')

        # 4. Update profile
        update_data = {"full_name": "Jane Smith"}
        response = self.client.patch(self.profile_url, update_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['full_name'], 'Jane Smith')

        # 5. Delete profile
        response = self.client.delete(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(CandidateProfile.objects.filter(user=self.candidate_user).exists())

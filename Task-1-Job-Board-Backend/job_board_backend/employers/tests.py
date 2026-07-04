from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import EmployerProfile

User = get_user_model()

class EmployersTests(APITestCase):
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
        self.profile_url = reverse('employer-profile')

    def test_create_employer_profile_unauthenticated(self):
        response = self.client.post(self.profile_url, {"company_name": "Test Company"})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_employer_profile_as_candidate(self):
        self.client.force_authenticate(user=self.candidate_user)
        response = self.client.post(self.profile_url, {"company_name": "Test Company"})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_employer_profile_lifecycle(self):
        self.client.force_authenticate(user=self.employer_user)
        
        # 1. Profile not found originally
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        
        # 2. Create profile
        data = {
            "company_name": "Tech Corp",
            "company_email": "tech@corp.com",
            "company_phone": "123456",
            "company_description": "We build tech",
            "website": "https://techcorp.com",
            "location": "San Francisco",
            "industry": "Software"
        }
        response = self.client.post(self.profile_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['company_name'], 'Tech Corp')
        self.assertTrue(EmployerProfile.objects.filter(user=self.employer_user).exists())

        # 3. Retrieve profile
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['company_name'], 'Tech Corp')

        # 4. Update profile
        update_data = {"company_name": "New Tech Corp"}
        response = self.client.patch(self.profile_url, update_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['company_name'], 'New Tech Corp')

        # 5. Delete profile
        response = self.client.delete(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(EmployerProfile.objects.filter(user=self.employer_user).exists())

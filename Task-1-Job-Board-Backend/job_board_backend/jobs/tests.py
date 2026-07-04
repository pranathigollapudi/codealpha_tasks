from datetime import date, timedelta
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from employers.models import EmployerProfile
from .models import JobListing

User = get_user_model()

class JobsTests(APITestCase):
    def setUp(self):
        self.employer_user = User.objects.create_user(
            username="employer_user",
            email="employer@example.com",
            password="pwd",
            role="EMPLOYER"
        )
        self.employer_profile = EmployerProfile.objects.create(
            user=self.employer_user,
            company_name="Innovate LLC"
        )
        self.candidate_user = User.objects.create_user(
            username="candidate_user",
            email="candidate@example.com",
            password="pwd",
            role="CANDIDATE"
        )
        self.jobs_url = reverse('job-list-create')
        self.search_url = reverse('job-search')

    def test_post_job_employer(self):
        self.client.force_authenticate(user=self.employer_user)
        data = {
            "title": "Software Engineer",
            "description": "Develop apps",
            "requirements": "Python expertise",
            "salary": "120000.00",
            "employment_type": "Full Time",
            "experience_required": 3,
            "location": "Remote",
            "category": "Engineering",
            "deadline": str(date.today() + timedelta(days=30))
        }
        response = self.client.post(self.jobs_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(JobListing.objects.count(), 1)
        self.assertEqual(JobListing.objects.first().title, "Software Engineer")

    def test_post_job_unauthorized(self):
        self.client.force_authenticate(user=self.candidate_user)
        data = {
            "title": "Software Engineer",
            "description": "Develop apps",
            "requirements": "Python",
            "salary": "90000.00",
            "employment_type": "Full Time",
            "experience_required": 1,
            "location": "Local",
            "category": "QA",
            "deadline": str(date.today() + timedelta(days=10))
        }
        response = self.client.post(self.jobs_url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_job_search_filters(self):
        self.client.force_authenticate(user=self.candidate_user)
        
        JobListing.objects.create(
            employer=self.employer_profile,
            title="Django Dev",
            description="Build websites",
            requirements="Django",
            salary=100000,
            employment_type="Full Time",
            experience_required=2,
            location="Chicago",
            category="Backend",
            deadline=date.today() + timedelta(days=5),
            is_active=True
        )
        JobListing.objects.create(
            employer=self.employer_profile,
            title="React Dev",
            description="Frontend work",
            requirements="React",
            salary=80000,
            employment_type="Remote",
            experience_required=1,
            location="Remote",
            category="Frontend",
            deadline=date.today() + timedelta(days=5),
            is_active=True
        )
        
        response = self.client.get(self.search_url, {"location": "Chicago"})
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['title'], "Django Dev")

        response = self.client.get(self.search_url, {"salary_min": 90000})
        self.assertEqual(len(response.data['results']), 1)
        
        response = self.client.get(self.search_url, {"keyword": "Frontend"})
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['title'], "React Dev")

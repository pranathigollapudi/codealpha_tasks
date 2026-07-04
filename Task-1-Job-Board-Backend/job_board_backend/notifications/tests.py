from datetime import date, timedelta
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from employers.models import EmployerProfile
from candidates.models import CandidateProfile
from resumes.models import Resume
from jobs.models import JobListing
from applications.models import JobApplication
from .models import Notification

User = get_user_model()

class NotificationsTests(APITestCase):
    def setUp(self):
        self.employer_user = User.objects.create_user(
            username="employer_user", email="emp@example.com", password="pwd", role="EMPLOYER"
        )
        self.employer_profile = EmployerProfile.objects.create(
            user=self.employer_user, company_name="Innovate LLC"
        )
        self.candidate_user = User.objects.create_user(
            username="candidate_user", email="cand@example.com", password="pwd", role="CANDIDATE"
        )
        self.candidate_profile = CandidateProfile.objects.create(
            user=self.candidate_user, full_name="Jane Applicant"
        )

        self.job = JobListing.objects.create(
            employer=self.employer_profile,
            title="Software Dev",
            description="Coding",
            requirements="Python",
            salary=90000,
            experience_required=1,
            location="Remote",
            category="Engineering",
            deadline=date.today() + timedelta(days=10),
            is_active=True
        )

        self.resume = Resume.objects.create(
            candidate=self.candidate_profile,
            resume_file=SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        )
        
        self.list_url = reverse('notification-list')

    def test_notification_creation_on_apply(self):
        JobApplication.objects.create(
            candidate=self.candidate_profile,
            job=self.job,
            resume=self.resume,
            cover_letter="Interested."
        )

        self.assertEqual(Notification.objects.count(), 1)
        notification = Notification.objects.first()
        self.assertEqual(notification.employer, self.employer_profile)
        self.assertIn("Jane Applicant", notification.message)

    def test_notification_lifecycle_employer(self):
        application = JobApplication.objects.create(
            candidate=self.candidate_profile,
            job=self.job,
            resume=self.resume,
            cover_letter="Interested."
        )
        notification = Notification.objects.first()
        update_url = reverse('notification-update', kwargs={'pk': notification.id})

        self.client.force_authenticate(user=self.candidate_user)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.employer_user)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertFalse(response.data['results'][0]['is_read'])

        response = self.client.patch(update_url, {"is_read": True})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(Notification.objects.first().is_read)

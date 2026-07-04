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
from .models import JobApplication

User = get_user_model()

class ApplicationsTests(APITestCase):
    def setUp(self):
        # Users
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

        # Job
        self.job = JobListing.objects.create(
            employer=self.employer_profile,
            title="Software Dev",
            description="Coding",
            requirements="Python",
            salary=90000,
            employment_type="Full Time",
            experience_required=1,
            location="Remote",
            category="Engineering",
            deadline=date.today() + timedelta(days=10),
            is_active=True
        )

        # Resume
        self.resume = Resume.objects.create(
            candidate=self.candidate_profile,
            resume_file=SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        )

        # URLs
        self.apply_url = reverse('job-apply', kwargs={'id': self.job.id})
        self.list_url = reverse('application-list')

    def test_apply_job_success(self):
        self.client.force_authenticate(user=self.candidate_user)
        data = {
            "cover_letter": "I would love to work here."
        }
        response = self.client.post(self.apply_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(JobApplication.objects.count(), 1)
        self.assertEqual(JobApplication.objects.first().cover_letter, "I would love to work here.")

    def test_apply_job_duplicate_prevented(self):
        self.client.force_authenticate(user=self.candidate_user)
        data = {"cover_letter": "Letter 1"}
        self.client.post(self.apply_url, data)
        
        # Second application
        response = self.client.post(self.apply_url, {"cover_letter": "Letter 2"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("already applied", str(response.data))

    def test_apply_inactive_job_prevented(self):
        self.client.force_authenticate(user=self.candidate_user)
        self.job.is_active = False
        self.job.save()

        response = self.client.post(self.apply_url, {"cover_letter": "Letter"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("inactive", str(response.data))

    def test_apply_past_deadline_prevented(self):
        self.client.force_authenticate(user=self.candidate_user)
        self.job.deadline = date.today() - timedelta(days=1)
        self.job.save()

        response = self.client.post(self.apply_url, {"cover_letter": "Letter"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("deadline", str(response.data))

    def test_application_list_visibility(self):
        # Create an application first
        application = JobApplication.objects.create(
            candidate=self.candidate_profile,
            job=self.job,
            resume=self.resume,
            cover_letter="Cover"
        )

        # 1. Candidate list check
        self.client.force_authenticate(user=self.candidate_user)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

        # 2. Employer list check
        self.client.force_authenticate(user=self.employer_user)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_status_update_permissions(self):
        application = JobApplication.objects.create(
            candidate=self.candidate_profile,
            job=self.job,
            resume=self.resume,
            cover_letter="Cover"
        )
        status_url = reverse('application-status-update', kwargs={'pk': application.id})

        # 1. Candidate tries to update status (should fail)
        self.client.force_authenticate(user=self.candidate_user)
        response = self.client.patch(status_url, {"status": "Shortlisted"})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        # 2. Employer updates status (should succeed)
        self.client.force_authenticate(user=self.employer_user)
        response = self.client.patch(status_url, {"status": "Shortlisted"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(JobApplication.objects.first().status, "Shortlisted")

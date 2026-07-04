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

User = get_user_model()

class ReportsTests(APITestCase):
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

        self.application = JobApplication.objects.create(
            candidate=self.candidate_profile,
            job=self.job,
            resume=self.resume,
            cover_letter="Interested."
        )

        self.report_url = reverse('dashboard-report')

    def test_dashboard_report_metrics(self):
        self.client.force_authenticate(user=self.candidate_user)
        response = self.client.get(self.report_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("jobs_summary", response.data)
        self.assertEqual(response.data["jobs_summary"]["total"], 1)
        self.assertEqual(response.data["jobs_summary"]["active"], 1)
        
        self.assertIn("users_summary", response.data)
        self.assertEqual(response.data["users_summary"]["total_employers"], 1)
        self.assertEqual(response.data["users_summary"]["total_candidates"], 1)
        
        self.assertIn("applications_summary", response.data)
        self.assertEqual(response.data["applications_summary"]["total_applications"], 1)
        self.assertEqual(response.data["applications_summary"]["applications_by_status"][0]["status"], "Applied")
        self.assertEqual(response.data["applications_summary"]["applications_by_status"][0]["count"], 1)

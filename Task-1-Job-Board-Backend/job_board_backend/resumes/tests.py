from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from candidates.models import CandidateProfile
from .models import Resume

User = get_user_model()

class ResumesTests(APITestCase):
    def setUp(self):
        self.candidate_user = User.objects.create_user(
            username="candidate_user",
            email="cand@example.com",
            password="pwd",
            role="CANDIDATE"
        )
        self.candidate_profile = CandidateProfile.objects.create(
            user=self.candidate_user,
            full_name="Jane Resume"
        )
        self.upload_url = reverse('resume-upload')
        self.detail_url = reverse('resume-detail')

    def test_resume_upload_pdf(self):
        self.client.force_authenticate(user=self.candidate_user)
        pdf_file = SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        response = self.client.post(self.upload_url, {"resume_file": pdf_file}, format='multipart')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Resume.objects.filter(candidate=self.candidate_profile).exists())

    def test_resume_upload_invalid_extension(self):
        self.client.force_authenticate(user=self.candidate_user)
        txt_file = SimpleUploadedFile("resume.txt", b"text content", content_type="text/plain")
        response = self.client.post(self.upload_url, {"resume_file": txt_file}, format='multipart')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Unsupported file extension", str(response.data))

    def test_resume_replace_behavior(self):
        self.client.force_authenticate(user=self.candidate_user)
        
        # Upload first resume
        pdf_file1 = SimpleUploadedFile("resume1.pdf", b"pdf content 1", content_type="application/pdf")
        self.client.post(self.upload_url, {"resume_file": pdf_file1}, format='multipart')
        self.assertEqual(Resume.objects.count(), 1)
        
        # Upload second resume (should replace the first)
        pdf_file2 = SimpleUploadedFile("resume2.pdf", b"pdf content 2", content_type="application/pdf")
        response = self.client.post(self.upload_url, {"resume_file": pdf_file2}, format='multipart')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Resume.objects.count(), 1)

    def test_resume_retrieve_and_delete(self):
        self.client.force_authenticate(user=self.candidate_user)
        
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        
        pdf_file = SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        self.client.post(self.upload_url, {"resume_file": pdf_file}, format='multipart')
        
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Resume.objects.filter(candidate=self.candidate_profile).exists())

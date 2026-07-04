from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model

User = get_user_model()

class AccountsTests(APITestCase):
    def setUp(self):
        self.register_url = reverse('register')
        self.login_url = reverse('login')

    def test_user_registration_candidate(self):
        data = {
            "username": "candidate_test",
            "email": "candidate_test@example.com",
            "password": "strong_password123",
            "role": "CANDIDATE"
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['user']['role'], 'CANDIDATE')
        self.assertTrue(User.objects.filter(username="candidate_test").exists())

    def test_user_registration_employer(self):
        data = {
            "username": "employer_test",
            "email": "employer_test@example.com",
            "password": "strong_password123",
            "role": "EMPLOYER"
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['user']['role'], 'EMPLOYER')
        self.assertTrue(User.objects.filter(username="employer_test").exists())

    def test_user_registration_duplicate_email(self):
        User.objects.create_user(username="test1", email="dup@example.com", password="pwd", role="CANDIDATE")
        data = {
            "username": "test2",
            "email": "dup@example.com",
            "password": "pwd",
            "role": "EMPLOYER"
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_jwt_login(self):
        user = User.objects.create_user(username="test_login", email="test_login@example.com", password="correct_pwd", role="CANDIDATE")
        data = {
            "username": "test_login",
            "password": "correct_pwd"
        }
        response = self.client.post(self.login_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        self.assertEqual(response.data['user']['username'], 'test_login')
        self.assertEqual(response.data['user']['role'], 'CANDIDATE')

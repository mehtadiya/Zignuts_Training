from django.contrib.auth.models import User
from rest_framework.test import APITestCase


class AuthTests(APITestCase):

    def test_register(self):
        data = {'username': 'amit', 'email': 'amit@example.com',
                'password': 'Sunrise@4821'}
        response = self.client.post('/api/auth/register/', data)
        self.assertEqual(response.status_code, 201)
        self.assertNotIn('password', response.data)

    def test_login_returns_tokens(self):
        User.objects.create_user('rahul', password='Sunrise@4821')
        data = {'username': 'rahul', 'password': 'Sunrise@4821'}
        response = self.client.post('/api/auth/login/', data)
        self.assertEqual(response.status_code, 200)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
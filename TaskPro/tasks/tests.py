from datetime import timedelta

from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APITestCase

from .models import Task


class TaskTests(APITestCase):

    def setUp(self):
        self.rahul = User.objects.create_user('rahul', password='Sunrise@4821')
        self.priya = User.objects.create_user('priya', password='Moonlight@7392')
        self.due = timezone.localdate() + timedelta(days=5)
        self.task = Task.objects.create(
            user=self.rahul, title='Study DRF', due_date=self.due
        )
        self.url = f'/api/tasks/{self.task.id}/'
        self.client.force_authenticate(user=self.rahul)

    def test_create(self):
        data = {'title': 'New task', 'due_date': self.due}
        response = self.client.post('/api/tasks/', data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.filter(user=self.rahul).count(), 2)

    def test_list(self):
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_retrieve(self):
        response = self.client.get(self.url)
        self.assertEqual(response.data['title'], 'Study DRF')

    def test_update(self):
        data = {'title': 'Updated', 'due_date': self.due, 'status': 'Completed'}
        response = self.client.put(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.task.refresh_from_db()
        self.assertEqual(self.task.status, 'Completed')

    def test_delete(self):
        response = self.client.delete(self.url)
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Task.objects.filter(id=self.task.id).exists())

    def test_invalid_data(self):
        data = {'title': 'ab', 'due_date': '2020-01-01'}
        response = self.client.post('/api/tasks/', data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('title', response.data)
        self.assertIn('due_date', response.data)

    def test_unauthenticated(self):
        self.client.force_authenticate(user=None)
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, 401)

    def test_other_user_blocked(self):
        self.client.force_authenticate(user=self.priya)
        self.assertEqual(self.client.get(self.url).status_code, 404)
        self.assertEqual(self.client.delete(self.url).status_code, 404)
        response = self.client.patch(self.url, {'title': 'Hacked'})
        self.assertEqual(response.status_code, 404)
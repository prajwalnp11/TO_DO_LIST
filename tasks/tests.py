from django.test import TestCase
from django.urls import reverse
from .models import Task

class TaskModelTest(TestCase):
    def test_task_creation(self):
        task = Task.objects.create(title="Test Task")
        self.assertEqual(task.title, "Test Task")
        self.assertFalse(task.complete)

class TaskViewsTest(TestCase):
    def test_complete_task_view(self):
        task = Task.objects.create(title="Test Complete Task")
        self.assertFalse(task.complete)
        
        response = self.client.get(reverse('complete_task', args=[task.id]))
        self.assertEqual(response.status_code, 302) # Redirects back to index
        
        task.refresh_from_db()
        self.assertTrue(task.complete)

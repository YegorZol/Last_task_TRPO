from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Application

class SiteTests(TestCase):
    fixtures = ['demo']

    def test_public_pages(self):
        for page in ['index', 'services', 'team', 'contacts', 'apply']:
            self.assertEqual(self.client.get(reverse(page)).status_code, 200)
        self.assertContains(self.client.get(reverse('index')), 'Рога и копыта')
        self.assertContains(self.client.get(reverse('team')), 'Иван Петров')
        self.assertNotContains(self.client.get(reverse('team')), '<img')

    def test_create_and_manage(self):
        response = self.client.post(reverse('apply'), {'name': 'Тест', 'email': 'test@example.com', 'service': 1, 'comment': 'Тестовая заявка'}, follow=True)
        item = Application.objects.get()
        self.assertContains(response, 'успешно сохранена')
        self.assertEqual(item.status, 'new')
        self.assertEqual(self.client.get(reverse('applications')).status_code, 302)
        url = reverse('update_application', args=[item.pk])
        self.assertEqual(self.client.post(url, {'action': 'delete'}).status_code, 302)
        self.assertTrue(Application.objects.filter(pk=item.pk).exists())
        admin = get_user_model().objects.create_superuser('admin', 'admin@example.com', 'test-password-123')
        self.client.force_login(admin)
        self.assertContains(self.client.get(reverse('applications')), 'test@example.com')
        self.client.post(url, {'action': 'save', 'status': 'done'})
        item.refresh_from_db()
        self.assertEqual(item.status, 'done')
        self.assertNotContains(self.client.get(reverse('applications') + '?status=new'), 'test@example.com')
        self.assertContains(self.client.get(reverse('applications') + '?status=done'), 'test@example.com')
        self.client.post(url, {'action': 'delete'})
        self.assertFalse(Application.objects.exists())

    def test_invalid_form(self):
        self.client.post(reverse('apply'), {'name': 'Тест', 'email': 'invalid', 'service': 1})
        self.assertFalse(Application.objects.exists())

from django.test import TestCase

# Create your tests here.
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class RegistrationTests(TestCase):
    def test_registration_creates_customer_and_logs_in(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newguest',
                'first_name': 'New',
                'last_name': 'Guest',
                'email': 'guest@example.com',
                'password1': 'StrongPass123!x',
                'password2': 'StrongPass123!x',
            },
        )

        user = User.objects.get(username='newguest')
        self.assertRedirects(response, reverse('home'))
        self.assertFalse(user.is_staff)
        self.assertIn('_auth_user_id', self.client.session)

    def test_customer_can_log_in_with_django_auth_view(self):
        User.objects.create_user(username='guest', password='StrongPass123!x')

        response = self.client.post(
            reverse('login'),
            {'username': 'guest', 'password': 'StrongPass123!x'},
        )

        self.assertRedirects(response, reverse('home'))
        self.assertIn('_auth_user_id', self.client.session)

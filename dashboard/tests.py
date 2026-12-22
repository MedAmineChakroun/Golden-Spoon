from django.test import TestCase

# Create your tests here.
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from reservations.models import Reservation
from django.utils import timezone
from datetime import timedelta


class DashboardAccessTests(TestCase):
    def test_customer_cannot_open_dashboard(self):
        customer = User.objects.create_user(username='customer', password='pass')
        self.client.force_login(customer)

        response = self.client.get(reverse('dashboard_home'))

        self.assertNotEqual(response.status_code, 200)

    def test_staff_can_open_dashboard(self):
        staff = User.objects.create_user(
            username='staff', password='pass', is_staff=True
        )
        self.client.force_login(staff)

        response = self.client.get(reverse('dashboard_home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dashboard')

    def test_staff_can_manage_a_customer_reservation(self):
        customer = User.objects.create_user(username='guest', password='pass')
        staff = User.objects.create_user(
            username='staff', password='pass', is_staff=True
        )
        reservation = Reservation.objects.create(
            user=customer,
            reservation_date=timezone.localdate() + timedelta(days=1),
            reservation_time='19:00',
            guests=2,
        )
        self.client.force_login(staff)

        response = self.client.post(
            reverse('admin_reservation_update', args=[reservation.pk]),
            {
                'reservation_date': reservation.reservation_date.isoformat(),
                'reservation_time': '20:00',
                'guests': 4,
                'special_requests': 'High chair',
            },
        )

        self.assertRedirects(response, reverse('manage_reservations'))
        reservation.refresh_from_db()
        self.assertEqual(reservation.guests, 4)
        self.assertEqual(reservation.user, customer)

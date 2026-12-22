from django.test import TestCase

# Create your tests here.
from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import ReservationForm
from .models import Reservation


class ReservationTests(TestCase):
    def setUp(self):
        self.customer = User.objects.create_user(
            username='guest', password='password123'
        )
        self.other_customer = User.objects.create_user(
            username='other', password='password123'
        )
        self.reservation = Reservation.objects.create(
            user=self.customer,
            reservation_date=timezone.localdate() + timedelta(days=1),
            reservation_time='19:00',
            guests=2,
        )

    def test_customer_can_create_reservation_for_self(self):
        self.client.force_login(self.customer)
        response = self.client.post(
            reverse('reservation_create'),
            {
                'reservation_date': (timezone.localdate() + timedelta(days=2)).isoformat(),
                'reservation_time': '20:00',
                'guests': 4,
                'special_requests': 'Window table',
            },
        )

        self.assertRedirects(response, reverse('my_reservations'))
        new_reservation = Reservation.objects.get(special_requests='Window table')
        self.assertEqual(new_reservation.user, self.customer)

    def test_customer_cannot_edit_or_cancel_another_customers_reservation(self):
        self.client.force_login(self.other_customer)

        edit_response = self.client.get(
            reverse('reservation_update', args=[self.reservation.pk])
        )
        cancel_response = self.client.post(
            reverse('reservation_delete', args=[self.reservation.pk])
        )

        self.assertEqual(edit_response.status_code, 404)
        self.assertEqual(cancel_response.status_code, 404)
        self.assertTrue(Reservation.objects.filter(pk=self.reservation.pk).exists())

    def test_customer_can_edit_and_cancel_own_reservation(self):
        self.client.force_login(self.customer)
        update_response = self.client.post(
            reverse('reservation_update', args=[self.reservation.pk]),
            {
                'reservation_date': self.reservation.reservation_date.isoformat(),
                'reservation_time': '20:00',
                'guests': 3,
                'special_requests': 'Quiet table',
            },
        )

        self.assertRedirects(update_response, reverse('my_reservations'))
        self.reservation.refresh_from_db()
        self.assertEqual(self.reservation.guests, 3)
        self.assertEqual(self.reservation.reservation_time.strftime('%H:%M'), '20:00')

        delete_response = self.client.post(
            reverse('reservation_delete', args=[self.reservation.pk])
        )
        self.assertRedirects(delete_response, reverse('my_reservations'))
        self.assertFalse(Reservation.objects.filter(pk=self.reservation.pk).exists())

    def test_past_date_and_out_of_hours_are_invalid(self):
        yesterday = timezone.localdate() - timedelta(days=1)
        past_booking = ReservationForm(
            {
                'reservation_date': yesterday.isoformat(),
                'reservation_time': '19:00',
                'guests': 2,
            }
        )
        closed_booking = ReservationForm(
            {
                'reservation_date': (timezone.localdate() + timedelta(days=1)).isoformat(),
                'reservation_time': '09:00',
                'guests': 2,
            }
        )

        self.assertFalse(past_booking.is_valid())
        self.assertIn('reservation_date', past_booking.errors)
        self.assertFalse(closed_booking.is_valid())
        self.assertIn('reservation_time', closed_booking.errors)

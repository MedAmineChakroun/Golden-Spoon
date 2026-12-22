from django.db import models

# Create your models here.
from datetime import time

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone


class Reservation(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reservations',
    )
    reservation_date = models.DateField()
    reservation_time = models.TimeField()
    guests = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(12)]
    )
    special_requests = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('reservation_date', 'reservation_time')

    def __str__(self):
        return f'{self.user.username} - {self.reservation_date} at {self.reservation_time}'

    def clean(self):
        super().clean()
        if self.reservation_date and self.reservation_date < timezone.localdate():
            raise ValidationError(
                {'reservation_date': 'Choose today or a future date.'}
            )
        if self.reservation_time and not time(11, 0) <= self.reservation_time <= time(22, 0):
            raise ValidationError(
                {'reservation_time': 'Reservations are available from 11:00 to 22:00.'}
            )

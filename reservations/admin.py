from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('user', 'reservation_date', 'reservation_time', 'guests', 'status')
    list_filter = ('status', 'reservation_date')
    search_fields = ('user__username', 'user__email')

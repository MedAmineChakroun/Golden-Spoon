from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ReservationForm
from .models import Reservation


@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(user=request.user)
    return render(
        request,
        'reservations/my_reservations.html',
        {'reservations': reservations},
    )


@login_required
def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            reservation.save()
            messages.success(request, 'Your reservation has been submitted.')
            return redirect('my_reservations')
    else:
        form = ReservationForm()
    return render(
        request,
        'reservations/reservation_form.html',
        {'form': form, 'title': 'Make a reservation'},
    )


@login_required
def reservation_update(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, user=request.user)
    if reservation.status in (Reservation.Status.CANCELLED, Reservation.Status.NO_SHOW):
        messages.error(request, 'Cancelled or no-show reservations cannot be edited.')
        return redirect('my_reservations')

    original_date = reservation.reservation_date
    original_time = reservation.reservation_time
    original_guests = reservation.guests

    if request.method == 'POST':
        form = ReservationForm(request.POST, instance=reservation)
        if form.is_valid():
            updated_reservation = form.save(commit=False)
            if (
                updated_reservation.reservation_date != original_date
                or updated_reservation.reservation_time != original_time
                or updated_reservation.guests != original_guests
            ):
                updated_reservation.status = Reservation.Status.PENDING
            updated_reservation.save()
            messages.success(request, 'Your reservation has been updated.')
            return redirect('my_reservations')
    else:
        form = ReservationForm(instance=reservation)
    return render(
        request,
        'reservations/reservation_form.html',
        {'form': form, 'title': 'Edit reservation'},
    )


@login_required
def reservation_delete(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, user=request.user)
    if reservation.status in (Reservation.Status.CANCELLED, Reservation.Status.NO_SHOW):
        messages.error(request, 'This reservation can no longer be cancelled.')
        return redirect('my_reservations')

    if request.method == 'POST':
        reservation.status = Reservation.Status.CANCELLED
        reservation.save(update_fields=('status',))
        messages.success(request, 'Your reservation has been cancelled.')
        return redirect('my_reservations')
    return render(
        request,
        'reservations/reservation_confirm_delete.html',
        {'reservation': reservation},
    )

from django.shortcuts import render

# Create your views here.
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from menu.models import MenuItem
from reservations.forms import ReservationForm
from reservations.models import Reservation


@staff_member_required
def home(request):
    return render(
        request,
        'dashboard/home.html',
        {
            'menu_item_count': MenuItem.objects.count(),
            'reservation_count': Reservation.objects.count(),
            'upcoming_reservations': Reservation.objects.filter(
                reservation_date__gte=timezone.localdate(),
                status__in=(
                    Reservation.Status.PENDING,
                    Reservation.Status.CONFIRMED,
                ),
            ).select_related('user')[:5],
        },
    )


@staff_member_required
def manage_reservations(request):
    reservations = Reservation.objects.select_related('user')
    return render(
        request,
        'dashboard/manage_reservations.html',
        {'reservations': reservations, 'now': timezone.now()},
    )


@staff_member_required
def reservation_confirm(request, pk):
    if request.method != 'POST':
        return redirect('manage_reservations')
    reservation = get_object_or_404(Reservation, pk=pk)
    reservation.status = Reservation.Status.CONFIRMED
    reservation.save(update_fields=('status',))
    messages.success(request, 'Reservation confirmed.')
    return redirect('manage_reservations')


@staff_member_required
def reservation_cancel(request, pk):
    if request.method != 'POST':
        return redirect('manage_reservations')
    reservation = get_object_or_404(Reservation, pk=pk)
    reservation.status = Reservation.Status.CANCELLED
    reservation.save(update_fields=('status',))
    messages.success(request, 'Reservation cancelled.')
    return redirect('manage_reservations')


@staff_member_required
def reservation_no_show(request, pk):
    if request.method != 'POST':
        return redirect('manage_reservations')
    reservation = get_object_or_404(Reservation, pk=pk)
    if (
        reservation.status != Reservation.Status.CONFIRMED
        or reservation.booking_datetime >= timezone.now()
    ):
        messages.error(
            request,
            'No-show is only allowed for a confirmed booking whose time has passed.',
        )
        return redirect('manage_reservations')
    reservation.status = Reservation.Status.NO_SHOW
    reservation.save(update_fields=('status',))
    messages.success(request, 'Reservation marked as no-show.')
    return redirect('manage_reservations')


@staff_member_required
def reservation_update(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        form = ReservationForm(request.POST, instance=reservation)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reservation updated.')
            return redirect('manage_reservations')
    else:
        form = ReservationForm(instance=reservation)
    return render(
        request,
        'reservations/reservation_form.html',
        {'form': form, 'title': f'Edit reservation for {reservation.user.username}'},
    )


@staff_member_required
def reservation_delete(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        reservation.delete()
        messages.success(request, 'Reservation deleted.')
        return redirect('manage_reservations')
    return render(
        request,
        'reservations/reservation_confirm_delete.html',
        {'reservation': reservation, 'admin_delete': True},
    )

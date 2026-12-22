from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='dashboard_home'),
    path('reservations/', views.manage_reservations, name='manage_reservations'),
    path(
        'reservations/<int:pk>/edit/',
        views.reservation_update,
        name='admin_reservation_update',
    ),
    path(
        'reservations/<int:pk>/delete/',
        views.reservation_delete,
        name='admin_reservation_delete',
    ),
    path(
        'reservations/<int:pk>/confirm/',
        views.reservation_confirm,
        name='admin_reservation_confirm',
    ),
    path(
        'reservations/<int:pk>/cancel/',
        views.reservation_cancel,
        name='admin_reservation_cancel',
    ),
    path(
        'reservations/<int:pk>/no-show/',
        views.reservation_no_show,
        name='admin_reservation_no_show',
    ),
]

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
]

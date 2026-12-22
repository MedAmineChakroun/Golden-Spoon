from django.urls import path

from . import views

urlpatterns = [
    path('', views.my_reservations, name='my_reservations'),
    path('new/', views.reservation_create, name='reservation_create'),
    path('<int:pk>/edit/', views.reservation_update, name='reservation_update'),
    path('<int:pk>/cancel/', views.reservation_delete, name='reservation_delete'),
]

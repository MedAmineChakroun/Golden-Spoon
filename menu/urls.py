from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu_list, name='menu_list'),
    path('item/<int:pk>/', views.menu_item_detail, name='menu_item_detail'),
    path('manage/', views.manage_menu, name='manage_menu'),
    path('manage/items/add/', views.item_create, name='item_create'),
    path('manage/items/<int:pk>/edit/', views.item_update, name='item_update'),
    path('manage/items/<int:pk>/delete/', views.item_delete, name='item_delete'),
    path('manage/categories/', views.manage_categories, name='manage_categories'),
    path(
        'manage/categories/add/',
        views.category_create,
        name='category_create',
    ),
    path(
        'manage/categories/<int:pk>/edit/',
        views.category_update,
        name='category_update',
    ),
    path(
        'manage/categories/<int:pk>/delete/',
        views.category_delete,
        name='category_delete',
    ),
]

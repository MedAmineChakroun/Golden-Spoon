from django.test import TestCase

# Create your tests here.
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, MenuItem


class MenuAccessTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Mains')
        self.item = MenuItem.objects.create(
            category=self.category,
            name='Garden pasta',
            description='Fresh herbs and seasonal vegetables.',
            price='18.00',
        )

    def test_customer_can_browse_menu(self):
        response = self.client.get(reverse('menu_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Garden pasta')

    def test_customer_cannot_open_menu_management(self):
        customer = User.objects.create_user(username='customer', password='pass')
        self.client.force_login(customer)

        response = self.client.get(reverse('manage_menu'))

        self.assertNotEqual(response.status_code, 200)

    def test_staff_can_create_menu_item(self):
        staff = User.objects.create_user(
            username='staff', password='pass', is_staff=True
        )
        self.client.force_login(staff)

        response = self.client.post(
            reverse('item_create'),
            {
                'category': self.category.pk,
                'name': 'Roast vegetables',
                'description': 'Market vegetables with herbs.',
                'price': '16.50',
                'image_url': '',
                'is_available': 'on',
            },
        )

        self.assertRedirects(response, reverse('manage_menu'))
        item = MenuItem.objects.get(name='Roast vegetables')

        update_response = self.client.post(
            reverse('item_update', args=[item.pk]),
            {
                'category': self.category.pk,
                'name': 'Seasonal vegetables',
                'description': 'Market vegetables with herbs.',
                'price': '17.00',
                'image_url': '',
                'is_available': 'on',
            },
        )
        self.assertRedirects(update_response, reverse('manage_menu'))
        self.assertTrue(
            MenuItem.objects.filter(name='Seasonal vegetables', price='17.00').exists()
        )

        delete_response = self.client.post(
            reverse('item_delete', args=[item.pk])
        )
        self.assertRedirects(delete_response, reverse('manage_menu'))
        self.assertFalse(MenuItem.objects.filter(pk=item.pk).exists())

    def test_category_with_menu_items_cannot_be_deleted(self):
        staff = User.objects.create_user(
            username='staff', password='pass', is_staff=True
        )
        self.client.force_login(staff)

        response = self.client.post(
            reverse('category_delete', args=[self.category.pk])
        )

        self.assertRedirects(response, reverse('manage_categories'))
        self.assertTrue(Category.objects.filter(pk=self.category.pk).exists())

    def test_staff_can_create_edit_and_delete_category(self):
        staff = User.objects.create_user(
            username='staff', password='pass', is_staff=True
        )
        self.client.force_login(staff)

        create_response = self.client.post(
            reverse('category_create'),
            {'name': 'Desserts', 'description': 'Something sweet'},
        )
        self.assertRedirects(create_response, reverse('manage_categories'))
        category = Category.objects.get(name='Desserts')

        update_response = self.client.post(
            reverse('category_update', args=[category.pk]),
            {'name': 'Puddings', 'description': 'A sweet finish'},
        )
        self.assertRedirects(update_response, reverse('manage_categories'))
        self.assertTrue(Category.objects.filter(pk=category.pk, name='Puddings').exists())

        delete_response = self.client.post(
            reverse('category_delete', args=[category.pk])
        )
        self.assertRedirects(delete_response, reverse('manage_categories'))
        self.assertFalse(Category.objects.filter(pk=category.pk).exists())

from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm, MenuItemForm
from .models import Category, MenuItem


def home(request):
    categories = Category.objects.all()
    featured_items = MenuItem.objects.filter(is_available=True)[:3]
    return render(
        request,
        'menu/home.html',
        {'categories': categories, 'featured_items': featured_items},
    )


def menu_list(request):
    items = MenuItem.objects.filter(is_available=True).select_related('category')
    categories = Category.objects.all()
    selected_category = request.GET.get('category')
    if selected_category:
        if not selected_category.isdecimal():
            raise Http404('The selected menu category does not exist.')
        category = get_object_or_404(Category, pk=int(selected_category))
        items = items.filter(category=category)
    return render(
        request,
        'menu/menu_list.html',
        {
            'items': items,
            'categories': categories,
            'selected_category': selected_category,
        },
    )


def menu_item_detail(request, pk):
    item = get_object_or_404(MenuItem, pk=pk, is_available=True)
    return render(request, 'menu/menu_item_detail.html', {'item': item})


@staff_member_required
def manage_menu(request):
    items = MenuItem.objects.select_related('category')
    return render(request, 'menu/manage_menu.html', {'items': items})


@staff_member_required
def item_create(request):
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Menu item created.')
            return redirect('manage_menu')
    else:
        form = MenuItemForm()
    return render(request, 'menu/item_form.html', {'form': form, 'title': 'Add menu item'})


@staff_member_required
def item_update(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Menu item updated.')
            return redirect('manage_menu')
    else:
        form = MenuItemForm(instance=item)
    return render(request, 'menu/item_form.html', {'form': form, 'title': 'Edit menu item'})


@staff_member_required
def item_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Menu item deleted.')
        return redirect('manage_menu')
    return render(request, 'menu/item_confirm_delete.html', {'item': item})


@staff_member_required
def manage_categories(request):
    categories = Category.objects.all()
    return render(request, 'menu/manage_categories.html', {'categories': categories})


@staff_member_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created.')
            return redirect('manage_categories')
    else:
        form = CategoryForm()
    return render(
        request, 'menu/category_form.html', {'form': form, 'title': 'Add category'}
    )


@staff_member_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated.')
            return redirect('manage_categories')
    else:
        form = CategoryForm(instance=category)
    return render(
        request, 'menu/category_form.html', {'form': form, 'title': 'Edit category'}
    )


@staff_member_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        if category.items.exists():
            messages.error(
                request,
                'Reassign or delete this category’s menu items before deleting it.',
            )
            return redirect('manage_categories')
        messages.success(request, 'Category deleted.')
        category.delete()
        return redirect('manage_categories')
    return render(request, 'menu/category_confirm_delete.html', {'category': category})

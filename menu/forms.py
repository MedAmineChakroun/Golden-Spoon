from django import forms

from .models import Category, MenuItem


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ('name', 'description')


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = (
            'category',
            'name',
            'description',
            'price',
            'image_url',
            'is_available',
        )
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01'}),
        }

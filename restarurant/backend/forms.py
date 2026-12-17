from django import forms
from .models import Category, MenuItem
from django.core.exceptions import ValidationError

class CategoryForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = Category
        fields = ['title', 'status']

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "e.g. Appetizers, Main Course, Desserts",
                }
            ),
            "status": forms.CheckboxInput(),
        }

        # Optional: human-readable label shown beside each field.
        # Without this, Django auto-generates labels from field names
        # ("is_active" would appear as "Is active").
        labels = {
            "title": "Category Name",
            "status": "Available",
        }

        # Optional: friendly messages for Django's built-in validators.
        # The inner keys are error codes raised by those validators;
        # our own rules in clean_title() below raise ValidationError
        # with their own messages instead.
        error_messages = {
            "title": {
                "max_length": "Category name must be at most 50 characters.",
                "min_length": "Category name must be at least 2 characters.",
                "required": "Category name is required.",
            },
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if not title:
            raise ValidationError("Category is required.")
        if len(title) > 50:
            raise ValidationError("Category cannot exceed 50 characters.")
        if len(title) < 3:
            raise ValidationError("Category must be at least 3 characters long.")
        if Category.objects.filter(title=title).exists() and not self.instance.pk:
            raise ValidationError("A category with this name already exists.")
        return title

class MenuItemForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['category'].queryset = Category.objects.filter(status=True).order_by('title')

    class Meta:
        model = MenuItem
        fields = ['category','title', 'description', 'price',  'available']

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "e.g. Caesar Salad, Grilled Chicken",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "placeholder": "Provide a brief description of the menu item.",
                    "rows": 2,
                }
            ),
            "price": forms.NumberInput(
                attrs={
                    "placeholder": "e.g. 9.99",
                    "step": "0.1",  # Allows decimal input
                }
            ),
            "category": forms.Select(),
            "available": forms.CheckboxInput(),
        }

        labels = {
            "title": "Menu Item Name",
            "description": "Description",
            "price": "Price",
            "category": "Category",
            "available": "Available",
        }

        error_messages = {
            "title": {
                "max_length": "Menu item name must be at most 50 characters.",
                "min_length": "Menu item name must be at least 2 characters.",
                "required": "Menu item name is required.",
            },
            "price": {
                "invalid": "Enter a valid price.",
                "required": "Price is required.",
            },
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if not title:
            raise ValidationError("Menu item name is required.")
        if len(title) > 50:
            raise ValidationError("Menu item name cannot exceed 50 characters.")
        if len(title) < 3:
            raise ValidationError("Menu item name must be at least 3 characters long.")
        if MenuItem.objects.filter(title=title).exists() and not self.instance.pk:
            raise ValidationError("A menu item with this name already exists.")
        return title

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is None:
            raise ValidationError("Price is required.")
        if price <= 10:
            raise ValidationError("Price must be greater than ten.")
        if price > 1000:
            raise ValidationError("Price must be less than or equal to 1000.")
        return price
    def clean_category(self):
        category = self.cleaned_data.get('category')
        if not category:
            raise ValidationError("Category is required.")
        return category
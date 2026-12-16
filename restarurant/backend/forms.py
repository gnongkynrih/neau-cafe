from django import forms
from .models import Category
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
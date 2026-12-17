from django.shortcuts import render

from .forms import CategoryForm, MenuItemForm
from .models import Category,MenuItem
from django.urls import reverse_lazy
    
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

class CategoryListView(ListView):
    model = Category
    template_name = 'category/index.html'
    context_object_name = 'categories'
    paginate_by = 10  # Number of categories to display per page

class CategoryCreateView(CreateView):
    model = Category
    template_name = 'category/create.html'
    form_class = CategoryForm
    success_url = reverse_lazy('backend:category_index')  # Redirect to the category list after successful creation

class CategoryUpdateView(UpdateView):
    model = Category
    template_name = 'category/edit.html'
    form_class = CategoryForm
    success_url = reverse_lazy('backend:category_index')  # Redirect to the category list after successful update

class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'category/delete.html'
    success_url = reverse_lazy('backend:category_index')  # Redirect to the category list after successful deletion

#views for MenuItem
class MenuItemListView(ListView):
    model = MenuItem
    template_name = 'menu_item/index.html'
    context_object_name = 'menu_items'
    paginate_by = 1  # Number of menu items to display per page

class MenuItemCreateView(CreateView):
    model = MenuItem
    template_name = 'menu_item/create.html'
    form_class = MenuItemForm
    success_url = reverse_lazy('backend:menu_item_index')  # Redirect to the menu item list after successful creation

class MenuItemUpdateView(UpdateView):
    model = MenuItem
    template_name = 'menu_item/edit.html'
    form_class = MenuItemForm
    success_url = reverse_lazy('backend:menu_item_index')  # Redirect to the menu item list after successful update

class MenuItemDeleteView(DeleteView):
    model = MenuItem
    template_name = 'menu_item/delete.html'
    success_url = reverse_lazy('backend:menu_item_index')  # Redirect to the menu item list after successful deletion

from django.urls import path
from . import views

urlpatterns = [
    path('category/', views.index, name='category_index'),
    path('category/create', views.CategoryCreate, name='category_create'),  
    path('category/edit/<int:id>/', views.CategoryEdit, name='category_edit'),
    path('category/delete/<int:id>/', views.CategoryDelete, name='category_delete'),
]
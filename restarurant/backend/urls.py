from django.urls import path
from . import views

app_name = "backend"

urlpatterns = [
    path('category/', views.CategoryListView.as_view(), name='category_index'),
    path('category/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('category/edit/<int:pk>/', views.CategoryUpdateView.as_view(), name='category_edit'),
    path('category/delete/<int:pk>/', views.CategoryDeleteView.as_view(), name='category_delete'),
]
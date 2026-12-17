from django.urls import path
from . import views

app_name = "backend"

urlpatterns = [
    path('category/', views.CategoryListView.as_view(), name='category_index'),
    path('category/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('category/edit/<int:pk>/', views.CategoryUpdateView.as_view(), name='category_edit'),
    path('category/delete/<int:pk>/', views.CategoryDeleteView.as_view(), name='category_delete'),

    #views for MenuItem
    path('menu_item/', views.MenuItemListView.as_view(), name='menu_item_index'),
    path('menu_item/create/', views.MenuItemCreateView.as_view(), name='menu_item_create'),
    path('menu_item/edit/<int:pk>/', views.MenuItemUpdateView.as_view(), name='menu_item_edit'),
    path('menu_item/delete/<int:pk>/', views.MenuItemDeleteView.as_view(), name='menu_item_delete'),
]
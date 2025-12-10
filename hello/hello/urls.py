"""
URL configuration for hello project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('myapp/', include('myapp.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('article/<int:article_id>/', views.article_detail, name='article_detail'),

    path('users/', views.user_list, name='user_list'),
    path('users/<int:user_id>/', views.user_detail, name='user_detail'),
    path('users/<int:user_id>/edit/', views.user_edit, name='user_edit'),
    path('users/<int:user_id>/delete/', views.user_delete, name='user_delete'),


    path('reg/', views.register, name='register'),
    path('profile/<int:user_id>/', views.profile, name='profile'),


    # --- Простая связь 1:1 (SimpleUser ↔ Account)
    path('simple-users/', views.simple_user_list, name='simple_user_list'),
    path('simple-users/create/', views.simple_user_create, name='simple_user_create'),
    path('simple-users/<int:user_id>/', views.simple_user_detail, name='simple_user_detail'),
    path('simple-users/<int:user_id>/edit/', views.simple_user_edit, name='simple_user_edit'),
    path('simple-users/<int:user_id>/delete/', views.simple_user_delete, name='simple_user_delete'),



    # Company CRUD
    path('companies/', views.company_list, name='company_list'),
    path('companies/create/', views.company_create, name='company_create'),
    path('companies/<int:company_id>/', views.company_detail, name='company_detail'),
    path('companies/<int:company_id>/edit/', views.company_edit, name='company_edit'),
    path('companies/<int:company_id>/delete/', views.company_delete, name='company_delete'),

    # Product CRUD (связанный с компанией)
    path('companies/<int:company_id>/products/create/', views.product_create, name='product_create'),
    path('products/<int:product_id>/edit/', views.product_edit, name='product_edit'),
    path('products/<int:product_id>/delete/', views.product_delete, name='product_delete'),


]



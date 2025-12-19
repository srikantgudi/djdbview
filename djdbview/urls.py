"""
URL configuration for djdbview project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from djdbapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('categories', views.categories, name='categories'),
    path('products', views.products, name='products'),
    path('category/<int:catid>/products/', views.category_products, name='category_products'),
    path('customers/', views.customers, name='customers'),
    path('customer/<custid>/orders/', views.custorders, name='custorders'),
    path('orders/', views.orders, name='orders'),
    path('order/<int:orderid>/details', views.orderdetails, name='orderdetails'),
]

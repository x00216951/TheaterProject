"""
URL configuration for TheaterBooking project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path
from bookings import admin
from bookings.views import add_to_basket, basket_view, remove_from_basket 
from django.contrib import admin  




urlpatterns = [
    path('admin/', admin.site.urls),
    path('basket/', basket_view, name='basket'),
    path('add/<int:product_id>/', add_to_basket, name='add_to_basket'),
    path('remove/<int:product_id>/', remove_from_basket, name='remove_from_basket'),
]

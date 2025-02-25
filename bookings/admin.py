from django.contrib import admin
from .models import Product, Basket, BasketItem  # Add models here if needed
from django.contrib import admin


admin.site.register(Product)
admin.site.register(Basket)
admin.site.register(BasketItem)

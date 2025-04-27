from django.db import models
from shop.models import Product, Event
from seating.models import SeatBooking

class Cart(models.Model):
    cart_id = models.CharField(max_length=250, blank=True)
    date_added = models.DateField(auto_now_add=True)

class Meta:
    db_table = 'Cart'
    ordering = ['date_added']

    def __str__(self):
        return self.cart_id
    
class CartItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True)  # Allow NULL
    event = models.ForeignKey(Event, on_delete=models.CASCADE, null=True, blank=True)  # New Event field
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    active = models.BooleanField(default=True)
    seats = models.JSONField(default=dict)
    time = models.CharField(max_length=30)

class Meta:
    db_table = 'CartItem'

def sub_total(self):
        if self.product:
            return self.product.price * self.quantity
        elif self.event:
            return self.event.price * self.quantity
        return 0

def __str__(self):
        return self.product.name if self.product else self.event.title
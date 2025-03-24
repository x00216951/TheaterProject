from django.contrib import admin
from .models import Theatre, SeatBooking, Seat
# Register your models here.

admin.site.register(Theatre)
admin.site.register(SeatBooking)
admin.site.register(Seat)
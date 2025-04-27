from django.db import models
import uuid
from shop.models import Event

class Theatre(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    name = models.CharField(max_length=100)
    no_seats = models.IntegerField()


class Seat(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    theatre_id = models.ForeignKey(Theatre,
                                   on_delete=models.CASCADE)
    row = models.CharField(max_length=2)
    number = models.IntegerField()



class SeatBooking(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    seat_id = models.ForeignKey(Seat,
                                on_delete=models.CASCADE)
    event_id = models.ForeignKey(Event,
                                 related_name='booked_seats',
                                 on_delete=models.CASCADE)
    cust_name = models.CharField(max_length=220)
    cust_email = models.EmailField()
    time = models.CharField(max_length=30)

    
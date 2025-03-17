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
                                   related_name='seats',
                                   on_delete=models.CASCADE),
    event_id = models.ForeignKey(Event,
                                 related_name='seats',
                                 on_delete=models.CASCADE)
    booked = models.BooleanField(),
    row = models.CharField(max_length=2),
    number = models.IntegerField(),
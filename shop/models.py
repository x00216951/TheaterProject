from django.db import models
import uuid
from django.views.generic import CreateView
from django.urls import reverse

def default_days():
    return {
        "monday": [],
        "tuesday": [],
        "wednesday": [],
        "thursday": [],
        "friday": [],
        "saturday": [],
        "sunday": []
    }

class Event(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='event-images/')
    poster = models.ImageField(upload_to='event-posters/')
    day = models.JSONField(default=default_days)  
    rating = models.FloatField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('shop/event_detail', args=[str(self.id)])
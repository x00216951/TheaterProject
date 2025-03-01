from django.db import models
import uuid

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
    time = models.JSONField(default=list)  # General list of times (if needed)
    day = models.JSONField(default=default_days)  # Days of week with their times
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.title

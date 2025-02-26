from django.db import models
import uuid

class Event(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='media/event-images/')
    poster = models.ImageField(upload_to='media/event-posters/')
    time = models.JSONField(default=list)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.title
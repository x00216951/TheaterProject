from django.db import models
from shop.models import Event
from django.urls import reverse
import uuid

class Actor(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    fname = models.CharField(max_length=150)
    lname = models.CharField(max_length=150)
    portrait = models.ImageField(upload_to='actor_images/')
    event = models.ManyToManyField(Event, through="EventActor", related_name='event_actors')
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.fname + self.lname

    def get_absolute_url(self):
        return reverse('actor_detail', kwargs={'pk': self.pk})

class EventActor(models.Model):
    actor = models.ForeignKey(Actor, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    role = models.CharField(max_length=100)




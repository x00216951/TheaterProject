from django.db import models
import uuid
from django.urls import reverse
from django.contrib.auth.models import User
from django.conf import settings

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
    average_rating = models.FloatField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def update_average_rating(self):
        avg_rating = self.reviews.aggregate(models.Avg("rating"))["rating__avg"]
        self.average_rating = avg_rating if avg_rating is not None else 0
        self.save()

    def __str__(self):
        return self.title
    
    def __str__(self):
        return f"{self.title} - {self.average_rating}/5"

    def get_absolute_url(self):
        return reverse('event_detail', kwargs={'pk': self.pk})


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'Product'

    def __str__(self):
        return self.name
    

class Review(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)  
        self.event.update_average_rating()  

    def __str__(self):
        return f"{self.user.username} - {self.rating}/5"


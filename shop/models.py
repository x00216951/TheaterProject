from django.db import models
import uuid

class Event(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='event-images/')
    poster = models.ImageField(upload_to='event-posters/')
    time = models.JSONField(default=list)
    rating = models.FloatField(default=0)

    def __str__(self):
<<<<<<< Updated upstream
        return self.title
=======
        return self.title

from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'Product'

    def __str__(self):
        return self.name
>>>>>>> Stashed changes

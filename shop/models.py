from django.db import models

# Create your models here.
class Event(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='')
    poster = models.ImageField(upload_to='')
    time = models.JSONField(default=list)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.title
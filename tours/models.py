from django.db import models


class Package(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.IntegerField()

    image = models.ImageField(upload_to='packages/')
    itinerary = models.FileField(upload_to='itineraries/', blank=True, null=True)

    is_featured = models.BooleanField(default=False)
    def __str__(self):
        return self.name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
class CustomTrip(models.Model):
    destination = models.CharField(max_length=200)
    days = models.IntegerField()
    passengers = models.IntegerField()
    travel_mode = models.CharField(max_length=100)
    requirements = models.TextField()
    places = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return self.destination
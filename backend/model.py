from django.db import models
from django.contrib.auth.models import User

class Service(models.Model):
    service_name = models.CharField(max_length=255)
    description = models.TextField()
    rating = models.DecimalField(max_digits=3, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_of_service = models.CharField(max_length=100)
    sample_image = models.ImageField(upload_to='services/')
    name_of_the_expert = models.CharField(max_length=255)

    def __str__(self):
        return self.service_name
from django.db import models
from django.conf import settings


class Subscription(models.Model):

    member = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    active = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.member.username


class Property(models.Model):

    PROPERTY_TYPES = (
        ('house', 'Maison'),
        ('apartment', 'Appartement'),
        ('shop', 'Magasin'),
        ('office', 'Bureau'),
        ('land', 'Terrain'),
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)

    description = models.TextField()

    property_type = models.CharField(
        max_length=50,
        choices=PROPERTY_TYPES
    )

    price = models.DecimalField(max_digits=12, decimal_places=2)

    city = models.CharField(max_length=100)

    address = models.CharField(max_length=255)

    bedrooms = models.IntegerField(default=0)

    bathrooms = models.IntegerField(default=0)

    area = models.FloatField()

    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class PropertyImage(models.Model):

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(upload_to='properties/')
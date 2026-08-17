from django.db import models

# Create your models here.
class Restaurant(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    city = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    cuisine = models.CharField(max_length=100)
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    rating = models.DecimalField(
        max_digits = 3,
        decimal_places=1,
        default=0.0
    )
    is_open = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
        
    

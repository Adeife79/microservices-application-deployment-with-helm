from django.db import models

# Create your models here.

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ("Main Meal", "Main Meal"),
        ("Rice", "Rice"),
        ("Soup", "Soup"),
        ("Swallow", "Swallow"),
        ("Drinks", "Drinks"),
        ("Dessert", "Dessert"),
        ("Fast Food", "Fast Food"),
        ("Pastries", "Pastries"),
        ("Coffe", "Coffe"),
        ("Boba Tea", "Boba Tea"),
    ]

    restaurant_id = models.PositiveIntegerField()
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    available = models.BooleanField(default=True)
    image = models.ImageField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__ (self):
        return self.name

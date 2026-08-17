from django.db import models

# Create your models here.
class Delivery(models.Model):
    STATUS_CHOICES = [
        ("Assigned", "Assigned"),
        ("Picked Up", "Picked Up"),
        ("On the Way", "On the Way"),
        ("Delivered", "Delivered"),
        ("Failed", "Failed"),
    ]

    order_id = models.PositiveBigIntegerField()
    rider_name = models.CharField(max_length=100)
    rider_phone = models.CharField(max_length=20)
    delivery_address = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Assigned"
    )

    estimated_delivery_time = models.DateTimeField()
    delivered_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Delivery #{self.id}"

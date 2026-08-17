from django.db import models

# Create your models here.
class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ("ORDER_CREATED", "Order Created"),
        ("ORDER_CONFIRMED", "Order_Confirmed"),
        ("ORDER_CANCELLED", "Order Cancelled"),
        ("PAYMENT_FAILED", "Payment Failed"),
        ("PAYMENT_SUCCESS", "Payment Success"),
        ("DELIVERY_ASSIGNED", "Delivery Assigned"),
        ("DELIVERED", "Delivered"),
    ]

    recipient = models.EmailField()
    notification_type = models.CharField(
        max_length=50,
        choices=NOTIFICATION_TYPES
    )

    subject = models.CharField(max_length=255)
    message = models.TextField()
    is_sent = models.BooleanField(default=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]


    def __str__(self):
        return f"{self.notification_type} -> {self.recipient}"

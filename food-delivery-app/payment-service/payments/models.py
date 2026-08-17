import uuid
from django.db import models

# Create your models here.
class Payment(models.Model):
    PAYMENT_METHODS = [
        ("Card", "Card"),
        ("Bank Transfer", "Bank Transfer"),
        ("Cash", "Cash"),
        ("Wallet", "Wallet"),
    ]

    PAYMENT_STATUS = [
        ("Pending", "Pending"),
        ("Successful", "Successful"),
        ("Failed", "Failed"),
        ("Refunded", "Refunded"),
    ]

    order_id = models.PositiveIntegerField()

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=30,
        choices=PAYMENT_METHODS
    )

    status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default="Pending"
    )

    transaction_reference = models.CharField(
        max_length=50,
        unique=True,
        editable=False
    )

    paid_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.transaction_reference:
            self.transaction_reference = (
                uuid.uuid4().hex[:16].upper()
            )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.transaction_reference
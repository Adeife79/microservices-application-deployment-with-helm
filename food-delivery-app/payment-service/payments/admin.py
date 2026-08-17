from django.contrib import admin
from .models import Payment

# Register your models here.
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "transaction_reference",
        "order_id",
        "amount",
        "payment_method",
        "status",
        "paid_at",
    )

    list_filter = (
        "status",
        "payment_method",
    )

    search_fields = (
        "transaction_reference",
        "order_id",
    )

    ordering = (
        "-paid_at",
    )

    readonly_fields = (
        "transaction_reference",
        "paid_at",
    )
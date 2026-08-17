from django.contrib import admin
from .models import Delivery

# Register your models here.
@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order_id",
        "rider_name",
        "status",
        "estimated_delivery_time",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "rider_name",
        "order_id",
    )

    ordering = (
        "-created_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )
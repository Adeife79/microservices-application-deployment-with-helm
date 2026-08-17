from django.contrib import admin
from .models import *

# Register your models here.
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer_name",
        "restaurants_id",
        "status",
        "total_amount",
        "created_at",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "customer_name",
        "customer_phone",
    )

    inlines = [
        OrderItemInline,
    ]
from django.contrib import admin
from .models import Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "city",
        "cuisine",
        "rating",
        "is_open",
    )

    list_filter = (
        "city",
        "cuisine",
        "is_open",
    )

    search_fields = (
        "name",
        "city",
        "email",
    )

    ordering = (
        "name",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )



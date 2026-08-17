from django.contrib import admin
from .models import MenuItem

# Register your models here.
@admin.register(MenuItem)
class MenuAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "restaurant_id",
        "category",
        "price",
        "available",
    )

    list_filter = (
        "category",
        "available",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )
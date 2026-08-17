from django.contrib import admin
from .models import Notification

# Register your models here.
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = (
        "recipient",
        "notification_type",
        "is_sent",
        "sent_at",
        "created_at",
    )

    list_filter = (
        "notification_type",
        "is_sent",
    )

    search_fields = (
        "recipient",
        "subject",
    )

    ordering = ("-created_at",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )


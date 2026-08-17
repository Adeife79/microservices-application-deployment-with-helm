from rest_framework import serializers
from .models import Delivery

class DeliverySerializer(serializers.ModelSerializer):
    class Meta:
        model = Delivery
        fields = "__all__"

        read_only_fields = (
            "created_at",
            "updated_at",
        )

    def validate_rider_phone(self, value):
        if len(value) < 10:
            raise serializers.ValidationError(
                "Invalid phone number."
            )
        return value
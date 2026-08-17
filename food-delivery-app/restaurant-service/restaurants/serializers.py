from rest_framework import serializers
from .models import Restaurant

class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        fields = "__all__"
        read_only_fields = ("created_at", "updated_at")

    def validate_rating(self, value):
        if value < 0 or value > 5:
            raise serializers.ValidationError(
                "Rating must be between 0 and 5."
            )
        return value

    def validate(self, attrs):
        opening = attrs.get("opening_time")
        closing = attrs.get("closing_time")

        if opening and closing and opening >= closing:
            raise serializers.ValidationError({
                "closing_time": "Closing time must be later than opening time."
            })

        return attrs
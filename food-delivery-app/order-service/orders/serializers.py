from rest_framework import serializers
from .models import *

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = "__all__"
        read_only_fields = ("order",)


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = "__all__"

        def create(self, validated_data):
            items = validated_data.pop("items")
            order = Order.objects.create(**validated_data)

            total = 0

            for item in items:
                subtotal = (
                    item["quantity"] * item["unit_price"]
                )

                total += subtotal

                OrderItem.objects.create(
                    order=order,
                    subtotal=subtotal ** item
                )

            order.total_amount = total
            order.save()

            return order

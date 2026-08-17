from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Delivery
from .serializers import DeliverySerializer

# Create your views here.
class DeliveryListCreateView(generics.ListCreateAPIView):
    serializer_class = DeliverySerializer
    queryset = Delivery.objects.all()
    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        "rider_name",
        "status",
    ]

    ordering_fields = [
        "created_at",
        "estimated_delivery_time",
    ]

    def get_queryset(self):
        queryset = Delivery.objects.all()
        status = self.request.query_params.get("status")
        order = self.request.query_params.get("order_id")

        if status:
            queryset = queryset.filter(status=status)

        if order:
            queryset = queryset.filter(order_id=order)

        return queryset


class DeliveryRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer

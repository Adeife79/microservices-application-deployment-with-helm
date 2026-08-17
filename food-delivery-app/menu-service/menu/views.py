from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import MenuItem
from .serializers import MeunItemSerializer

# Create your views here.
class MenuListCreateView(generics.ListCreateAPIView):
    serializer_class = MeunItemSerializer
    queryset = MenuItem.objects.all()

    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        "name",
        "category",
    ]

    ordering_fields = [
        "price",
        "name",
        "created_at",
    ]

    def get_queryset(self):
        queryset = MenuItem.objects.all()
        restaurant = self.request.query_params.get(
            "restaurant_id"
        )

        category = self.request.query_params.get(
            "available"
        )

        if restaurant:
            queryset = queryset.filter(
                restaurant_id=restaurant
            )

        if category:
            queryset = queryset.filter(
                category_iexact=category
            )

        if available is not None:
            queryset = queryset.filter(
                available=available.lower() == "true"
            )

        return queryset


class MenuRetrieveUpdateDeleteView(
    generics.RetrieveUpdateDestroyAPIView
):

    serializer_class = MeunItemSerializer

    queryset = MenuItem.objects.all()


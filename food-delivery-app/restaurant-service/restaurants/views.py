from django.shortcuts import render
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination

from .models import Restaurant
from .serializers import RestaurantSerializer

# Create your views here.
class RestaurantPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


class RestaurantListCreateView(generics.ListCreateAPIView):
    serializer_class = RestaurantSerializer
    queryset = Restaurant.objects.all()

    pagination_class = RestaurantPagination

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    search_fileds = [
        "name",
        "city",
        "cuisine",
    ]

    ordering_fields = [
        "name",
        "rating",
        "city",
        "created_at",
    ]

    def get_queryset(self):
        queryset = Restaurant.objects.all()

        city = self.request.query_params.get("city")
        cuisine = self.request.query_params.get("cuisine")
        is_open = self.request.query_params.get("is_open")

        if city:
            queryset = queryset.filter(city__iexact=city)

        if cuisine: 
            queryset = queryset.filter(city__iexact=cuisine)

        if is_open:
            queryset = queryset.filter(is_open=is_open.lower() == "true")

        return queryset


class RestaurantRetrieveUpdateDeleteView(
    generics.RetrieveUpdateDestroyAPIView
):
    serializer_class = RestaurantSerializer
    queryset = Restaurant.objects.all()
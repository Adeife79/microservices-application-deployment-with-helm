from django.urls import path
from .views import RestaurantListCreateView, RestaurantRetrieveUpdateDeleteView

urlpatterns = [
    path(
        "",
        RestaurantListCreateView.as_view(),
        name="restaurant-list",
    ),

    path(
        "<int:pk>/",
        RestaurantRetrieveUpdateDeleteView.as_view(),
        name="restaurant-detail",
    ),
]
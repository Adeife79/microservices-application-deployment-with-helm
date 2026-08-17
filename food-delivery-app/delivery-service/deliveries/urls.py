from django.urls import path
from .views import DeliveryListCreateView, DeliveryRetrieveUpdateDeleteView

urlpatterns = [
    path("", DeliveryListCreateView.as_view(), name="delivery-list"),
    path("<int:pk>/", DeliveryRetrieveUpdateDeleteView.as_view(), name="delivery-detail"),
]
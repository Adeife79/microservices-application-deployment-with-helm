from django.urls import path
from .views import PaymentListCreateView, PaymentRetrieveUpdateDeleteView

urlpatterns = [
    path("", PaymentListCreateView.as_view(), name="payment-list"),
    path("<int:pk>/", PaymentRetrieveUpdateDeleteView.as_view(), name="payment-detail"),
]
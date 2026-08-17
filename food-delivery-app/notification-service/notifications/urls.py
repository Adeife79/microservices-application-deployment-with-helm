from django.urls import path
from .views import NotificationListCreateView, NotificationRetrieveUpdateDeleteView

urlpatterns = [
    path("", NotificationListCreateView.as_view(), name="notification-list"),
    path("<int:pk>/", NotificationRetrieveUpdateDeleteView.as_view(), name="notification-detail"),
]
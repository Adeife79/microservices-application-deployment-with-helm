from django.urls import path
from .views import MenuListCreateView, MenuRetrieveUpdateDeleteView

urlpatterns = [
    path("", MenuListCreateView.as_view(), name="menu-list"),
    path("<int:pk>/", MenuRetrieveUpdateDeleteView.as_view(), name="menu-detail"),
]
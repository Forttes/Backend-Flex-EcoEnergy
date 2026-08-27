# config/urls.py
from django.urls import include, path

urlpatterns = [
    path("", include("zonas.urls")),
]
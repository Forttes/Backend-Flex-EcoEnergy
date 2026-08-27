from django.urls import path, include

urlpatterns = [
    path('', include('zonas.urls')),
    path('zonas/', include('zonas.urls')),
]
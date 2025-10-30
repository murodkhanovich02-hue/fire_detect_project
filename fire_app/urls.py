from django.urls import path
from . import views

urlpatterns = [
    path('api/cameras/', views.CameraListCreateAPI.as_view(), name='camera-list'),
    path('api/fire-events/', views.FireEventListCreateAPI.as_view(), name='fireevent-list'),
    path('api/cameras/<int:pk>/detect/', views.detect_fire_from_camera, name='camera-detect'),
]

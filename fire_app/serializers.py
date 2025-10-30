from rest_framework import serializers
from .models import Camera, FireEvent

class CameraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Camera
        fields = ['id', 'name', 'url', 'is_active']


class FireEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = FireEvent
        fields = ['id', 'location', 'photo', 'date']

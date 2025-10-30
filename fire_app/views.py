import cv2
import numpy as np
import time
from django.http import JsonResponse
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Camera, FireEvent
from .serializers import CameraSerializer, FireEventSerializer


# === Kameralarni boshqarish API ===
class CameraListCreateAPI(generics.ListCreateAPIView):
    queryset = Camera.objects.all()
    serializer_class = CameraSerializer


# === Yong'in ma'lumotlarini qabul qiluvchi API ===
class FireEventListCreateAPI(generics.ListCreateAPIView):
    queryset = FireEvent.objects.all()
    serializer_class = FireEventSerializer
    parser_classes = (MultiPartParser, FormParser)


# === Olov aniqlash algoritmi ===
def detect_fire(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower = np.array([0, 120, 150])
    upper = np.array([50, 255, 255])
    mask = cv2.inRange(hsv, lower, upper)
    area = np.sum(mask > 0)
    total = mask.shape[0] * mask.shape[1]
    ratio = area / total
    return ratio > 0.15

# Звонкий - Голоса | Slowed//Jah Khalib - созвездие ангела//Xcho - зачерованная//Фарик Назарбаев - О ней
# === Kameradan olov aniqlash va rasmga olish ===
@api_view(['GET'])
def detect_fire_from_camera(request, pk):
    try:
        cam = Camera.objects.get(pk=pk, is_active=True)
    except Camera.DoesNotExist:
        return JsonResponse({'detail': 'Camera not found'}, status=404)

    cap = cv2.VideoCapture(cam.url)
    if not cap.isOpened():
        return JsonResponse({'detail': 'Camera stream not accessible'}, status=503)

    detections = 0
    frame_to_save = None

    for _ in range(3):
        ret, frame = cap.read()
        if not ret:
            continue
        if detect_fire(frame):
            detections += 1
            frame_to_save = frame
        time.sleep(0.3)

    cap.release()

    if detections >= 2 and frame_to_save is not None:
        filename = f"media/fire_photos/fire_{int(time.time())}.jpg"
        cv2.imwrite(filename, frame_to_save)

        FireEvent.objects.create(
            location=cam.name,
            photo=filename.replace('media/', ''),
        )
        return JsonResponse({'fire_detected': True, 'camera': cam.name})
    else:
        return JsonResponse({'fire_detected': False, 'camera': cam.name})

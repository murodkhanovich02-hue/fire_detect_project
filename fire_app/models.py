from django.db import models

class Camera(models.Model):
    name = models.CharField(max_length=200)
    url = models.CharField(max_length=1000)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class FireEvent(models.Model):
    location = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='fire_photos/')
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.location} - {self.date}"

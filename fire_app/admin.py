from django.contrib import admin

# Register your models here.
from .models import Camera, FireEvent

admin.site.register(FireEvent)
admin.site.register(Camera)
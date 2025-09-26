from django.contrib import admin
from .models import Video, Usuario

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "url", "descripcion")

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "correo")

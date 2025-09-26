from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio_view, name="inicio"),  
    path("usuarios/", views.usuarios_view, name="usuarios"),
    path("usuarios/agregar/", views.agregar_usuario, name="agregar_usuario"),
    path("videos/", views.videos_view, name="videos"),
    path("videos/agregar/", views.agregar_video, name="agregar_video"),
    path("creditos/", views.creditos_view, name="creditos"),
]

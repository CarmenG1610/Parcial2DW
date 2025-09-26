from django.shortcuts import render, redirect
from .models import Usuario, Video
from .forms import UsuarioForm, VideoForm

# 👇 Vista de inicio (menú principal)
def inicio_view(request):
    return render(request, "inicio.html")


def usuarios_view(request):
    usuarios = Usuario.objects.all()
    return render(request, "usuarios.html", {"usuarios": usuarios})


def videos_view(request):
    videos = Video.objects.all()
    return render(request, "videos.html", {"videos": videos})

def agregar_usuario(request):
    if request.method == "POST":
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("usuarios")
    else:
        form = UsuarioForm()
    return render(request, "form_usuario.html", {"form": form})


def agregar_video(request):
    if request.method == "POST":
        form = VideoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("videos")
    else:
        form = VideoForm()
    return render(request, "form_video.html", {"form": form})


def creditos_view(request):
    return render(request, "creditos.html")

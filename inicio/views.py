from django.shortcuts import render, get_object_or_404
from cursos.models import Curso
from .models import ContactMessage

def inicio(request):
    return render(request, "inicio/home.html")

def contacto(request):
    success = False
    if request.method == "POST":
        nombre = request.POST.get("usuario", "").strip()
        email = request.POST.get("email", "").strip()
        mensaje = request.POST.get("mensaje", "").strip()
        if nombre and mensaje:
            ContactMessage.objects.create(nombre=nombre, email=email or None, mensaje=mensaje)
            success = True
    return render(request, "inicio/contacto.html", {"success": success})

def curso_detalle(request, curso_id):
    curso = get_object_or_404(Curso, id=curso_id)
    return render(request, "inicio/curso_detalle.html", {'curso': curso})
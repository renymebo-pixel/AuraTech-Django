from django.shortcuts import render
from .models import Curso  # Verifica que en esta app 'contenido' exista el modelo Curso

# 1. Vista de Inicio
def principal(request):
    # Si principal.html está en contenido/templates/contenido/
    return render(request, 'inicio/principal.html') 

# 2. Vista de Cursos (La que jala la info del Admin)
def cursos(request):
    # Traemos todos los registros de la base de datos
    productos = Curso.objects.all()
    
    contexto = {
        'cursos': productos
    }
    # Ajustamos la ruta según tu estructura de carpetas
    return render(request, 'cursos/cursos.html', contexto)

# 3. Vista de Contacto
def contacto(request):
    return render(request, 'inicio/contacto.html')
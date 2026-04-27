from django.contrib import admin
# IMPORTANTE: Asegúrate de importar AMBOS modelos
from .models import Actividad, Curso 

# Registro sencillo para Curso
@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('nombre',) # Suponiendo que tu modelo Curso tiene un campo 'nombre'

# Tu registro de Actividad que ya corregimos
@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ('clave', 'curso', 'fecha_creacion')
    list_filter = ('curso', 'fecha_creacion')
    search_fields = ('clave', 'curso__nombre')
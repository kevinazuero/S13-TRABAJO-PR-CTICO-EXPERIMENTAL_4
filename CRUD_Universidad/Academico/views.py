from django.shortcuts import render, redirect
from .models import Curso
from django.contrib import messages
from django.conf import settings

# Create your views here.

def home(request):
	cursos = Curso.objects.all()
	messages.success(request, '¡Cursos listados!')

	# Pasar TODAS las configuraciones al template
	context = {
		'cursos': cursos,
		'product_name': settings.PRODUCT_NAME,
		'product_version': settings.PRODUCT_VERSION,
		'enable_reports': settings.ENABLE_REPORTS,
		'enable_notifications': settings.ENABLE_NOTIFICATIONS,
		'enable_advanced_search': settings.ENABLE_ADVANCED_SEARCH,
		'enable_statistics': settings.ENABLE_STATISTICS,
		'enable_export_excel': settings.ENABLE_EXPORT_EXCEL,
		'max_courses': settings.MAX_COURSES,
		'allow_bulk_delete': settings.ALLOW_BULK_DELETE,
	}

	return render(request, "gestionCursos.html", context)
def registrarCurso(request):
	codigo=request.POST['codigo']
	nombre=request.POST['nombre']
	creditos=request.POST['creditos']

	curso=Curso.objects.create(codigo=codigo,nombre=nombre,creditos=creditos)
	messages.success(request, '¡Curso registrado!')
	return redirect('/')

def editarCurso(request,codigo):
	curso = Curso.objects.get(codigo=codigo)
	return render(request, "editarCursos.html", {"curso": curso})

def editarCursoForm(request):
	codigo=request.POST['codigo']
	nombre=request.POST['nombre']
	creditos=request.POST['creditos']

	curso = Curso.objects.get(codigo=codigo)
	curso.nombre = nombre
	curso.creditos = creditos

	curso.save()
	messages.success(request, '¡Curso Actualizado!')
	return redirect('/')

def eliminarCurso(request,codigo):
	curso = Curso.objects.get(codigo=codigo)
	curso.delete()
	messages.success(request, '¡Curso Eliminado!')
	return redirect('/')


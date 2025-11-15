from django.shortcuts import render
from django.conf import settings
from Academico.models import Curso


def panel_estadisticas(request):
    if not settings.ENABLE_STATISTICS:
        return render(request, 'error_403.html')

    total_cursos = Curso.objects.count()
    total_creditos = sum([c.creditos for c in Curso.objects.all()])
    promedio_creditos = total_creditos / total_cursos if total_cursos > 0 else 0

    context = {
        'total_cursos': total_cursos,
        'total_creditos': total_creditos,
        'promedio_creditos': round(promedio_creditos, 2),
    }

    return render(request, 'estadisticas.html', context)
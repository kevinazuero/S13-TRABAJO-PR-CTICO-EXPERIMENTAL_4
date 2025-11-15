from django.http import HttpResponse
from Academico.models import Curso
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from django.conf import settings


def exportar_pdf(request):
    if not settings.ENABLE_REPORTS:
        return HttpResponse("Esta funcionalidad no está disponible", status=403)

    # Crear PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="cursos.pdf"'

    p = canvas.Canvas(response, pagesize=letter)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, 750, "Lista de Cursos")

    cursos = Curso.objects.all()
    y = 700
    p.setFont("Helvetica", 12)

    for curso in cursos:
        texto = f"{curso.codigo} - {curso.nombre} ({curso.creditos} créditos)"
        p.drawString(100, y, texto)
        y -= 30

    p.showPage()
    p.save()

    return response
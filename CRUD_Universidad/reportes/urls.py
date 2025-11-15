from django.urls import path
from . import views

urlpatterns = [
    path('exportar-pdf/', views.exportar_pdf, name='exportar_pdf'),
]
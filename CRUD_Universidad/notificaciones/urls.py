from django.urls import path
from . import views

urlpatterns = [
    path('enviar/', views.enviar_notificacion, name='enviar_notificacion'),
]
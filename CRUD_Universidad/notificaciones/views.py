from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings


def enviar_notificacion(request):
    if not settings.ENABLE_NOTIFICATIONS:
        return JsonResponse({'error': 'Funcionalidad no disponible'}, status=403)

    # Simulación de envío de notificación
    return JsonResponse({
        'status': 'success',
        'message': 'Notificación enviada correctamente'
    })
from django.contrib import admin
from django.urls import path, include
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Academico.urls'))
]

# ========================================
# RUTAS CONDICIONALES SEGÚN VARIANTE
# ========================================

if settings.ENABLE_REPORTS:
    urlpatterns += [
        path('reportes/', include('reportes.urls')),
    ]

if settings.ENABLE_NOTIFICATIONS:
    urlpatterns += [
        path('notificaciones/', include('notificaciones.urls')),
    ]

if settings.ENABLE_STATISTICS:
    urlpatterns += [
        path('estadisticas/', include('estadisticas.urls')),
    ]
"""
Configuración de Línea de Productos
Sistema de Gestión Académica - Universidad

Este archivo define las variantes del producto:
- PRODUCT_BASIC: Versión gratuita con funcionalidades limitadas
- PRODUCT_PREMIUM: Versión completa con todas las características
"""

# ========================================
# VARIANTE BÁSICA (Gratuita)
# ========================================
PRODUCT_BASIC = {
    'name': 'Sistema Académico BÁSICO',
    'version': '1.0',
    'ENABLE_REPORTS': False,           # Sin exportar PDF
    'ENABLE_NOTIFICATIONS': False,     # Sin notificaciones
    'ENABLE_ADVANCED_SEARCH': False,   # Búsqueda simple
    'ENABLE_STATISTICS': False,        # Sin estadísticas
    'ENABLE_EXPORT_EXCEL': False,      # Sin exportar Excel
    'MAX_COURSES': 50,                 # Límite de cursos
    'ALLOW_BULK_DELETE': False,        # Sin eliminación masiva
}

# ========================================
# VARIANTE PREMIUM (Completa)
# ========================================
PRODUCT_PREMIUM = {
    'name': 'Sistema Académico PREMIUM',
    'version': '1.0',
    'ENABLE_REPORTS': True,            # ✅ Exportar PDF
    'ENABLE_NOTIFICATIONS': True,      # ✅ Notificaciones
    'ENABLE_ADVANCED_SEARCH': True,    # ✅ Búsqueda avanzada
    'ENABLE_STATISTICS': True,         # ✅ Panel de estadísticas
    'ENABLE_EXPORT_EXCEL': True,       # ✅ Exportar Excel
    'MAX_COURSES': 999999,             # Sin límite
    'ALLOW_BULK_DELETE': True,         # ✅ Eliminación masiva
}

# ========================================
# SELECCIONAR VARIANTE ACTUAL
# ========================================
# Cambia entre PRODUCT_BASIC o PRODUCT_PREMIUM
CURRENT_PRODUCT = PRODUCT_BASIC  # 👈 CAMBIAR AQUÍ PARA PROBAR

# ========================================
# Función helper para verificar características
# ========================================
def is_feature_enabled(feature_name):
    """Verifica si una característica está habilitada en la variante actual"""
    return CURRENT_PRODUCT.get(feature_name, False)
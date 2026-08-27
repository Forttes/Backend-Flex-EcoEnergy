from django.shortcuts import render
from django.http import Http404
from .services import cargar_zonas, cargar_dispositivos

# ==========================================
# FUNCIONES DE LA FASE 1 (ya deben existir)
# ==========================================

def lista_zonas(request):
    """Lista todas las zonas disponibles"""
    zonas = cargar_zonas()
    contexto = {
        "zonas": zonas,
    }
    return render(request, "dispositivos/lista_zonas.html", contexto)


def detalle_zona(request, zona_id):
    """Muestra el detalle de una zona específica"""
    zonas = cargar_zonas()
    dispositivos = cargar_dispositivos()
    
    # Buscar la zona por su ID
    zona = None
    for z in zonas:
        if z["id"] == zona_id:
            zona = z
            break
    
    # Si no existe la zona, lanzar error 404
    if zona is None:
        raise Http404("Zona no encontrada")
    
    # Filtrar dispositivos de esta zona
    dispositivos_zona = []
    for d in dispositivos:
        if d["zona_id"] == zona_id:
            dispositivos_zona.append(d)
    
    # Calcular consumo total
    consumo_total = sum(d["consumo_kwh"] for d in dispositivos_zona)
    
    # Calcular estado
    if consumo_total <= zona["limite_kwh"]:
        estado = "NORMAL"
        estado_clase = "text-success"
    else:
        estado = "ALERTA"
        estado_clase = "text-danger"
    
    contexto = {
        "zona": zona,
        "dispositivos": dispositivos_zona,
        "consumo_total": consumo_total,
        "estado": estado,
        "estado_clase": estado_clase,
    }
    return render(request, "dispositivos/detalle_zona.html", contexto)



def resumen_zonas(request):
    """Muestra un resumen de consumo por zona"""
    zonas = cargar_zonas()
    dispositivos = cargar_dispositivos()
    
    
    dispositivos_por_zona = {}
    for d in dispositivos:
        zona_id = d["zona_id"]
        if zona_id not in dispositivos_por_zona:
            dispositivos_por_zona[zona_id] = []
        dispositivos_por_zona[zona_id].append(d)
    
    
    resumen = []
    for zona in zonas:
        zona_id = zona["id"]
        dispositivos_zona = dispositivos_por_zona.get(zona_id, [])
        
        cantidad = len(dispositivos_zona)
        consumo_total = sum(d["consumo_kwh"] for d in dispositivos_zona)
        limite = zona["limite_kwh"]
        
        
        if consumo_total <= limite:
            estado = "DENTRO DEL LÍMITE"
            estado_clase = "text-success bg-success-subtle"
        else:
            estado = "LÍMITE SUPERADO"
            estado_clase = "text-danger bg-danger-subtle"
        
        resumen.append({
            "id": zona_id,
            "nombre": zona["nombre"],
            "cantidad": cantidad,
            "consumo_total": consumo_total,
            "limite": limite,
            "estado": estado,
            "estado_clase": estado_clase,
        })
    
    
    total_zonas = len(zonas)
    total_dispositivos = len(dispositivos)
    consumo_general = sum(d["consumo_kwh"] for d in dispositivos)
    
    
    contexto = {
        "resumen": resumen,
        "total_zonas": total_zonas,
        "total_dispositivos": total_dispositivos,
        "consumo_general": consumo_general,
    }
    
    return render(request, "dispositivos/resumen_zonas.html", contexto)
from django.shortcuts import render
from django.http import Http404
from .utils import obtener_zonas, obtener_zona_por_id

def lista_zonas(request):
    """Vista para listar todas las zonas"""
    zonas = obtener_zonas()
    context = {
        'zonas': zonas,
        'titulo': 'Zonas de Consumo'
    }
    return render(request, 'zonas/lista_zonas.html', context)

def detalle_zona(request, zona_id):
    """Vista para mostrar el detalle de una zona"""
    zona = obtener_zona_por_id(zona_id)
    
    if zona is None:
        raise Http404("La zona solicitada no existe")
    
    context = {
        'zona': zona,
        'titulo': f'Detalle: {zona["nombre"]}'
    }
    return render(request, 'zonas/detalle_zona.html', context)
import json
import os
from django.conf import settings

def cargar_json(nombre_archivo):
    """
    Carga un archivo JSON desde la carpeta data/
    Retorna lista vacía si no existe o hay error
    """
    ruta = os.path.join(settings.BASE_DIR, 'data', nombre_archivo)
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def obtener_zonas():
    """
    Obtiene todas las zonas con sus dispositivos y cálculos
    Retorna lista de zonas enriquecidas
    """
    # Cargar datos
    zonas = cargar_json('zonas.json')
    dispositivos = cargar_json('dispositivos.json')
    categorias = cargar_json('categorias.json')
    
    # Crear diccionarios para búsqueda rápida
    categorias_dict = {categoria['id']: categoria for categoria in categorias}
    
    # Procesar cada zona
    for zona in zonas:
        # 1. Filtrar dispositivos de esta zona
        zona['dispositivos'] = [
            dispositivo for dispositivo in dispositivos
            if dispositivo.get('zona_id') == zona['id']
        ]
        
        # 2. Agregar categoría a cada dispositivo
        for dispositivo in zona['dispositivos']:
            categoria_id = dispositivo.get('categoria_id')
            dispositivo['categoria'] = categorias_dict.get(categoria_id, {})
        
        # 3. Calcular consumo total
        zona['consumo_total'] = sum(
            dispositivo.get('consumo_kwh', 0) 
            for dispositivo in zona['dispositivos']
        )
        
        # 4. Determinar estado
        if zona['consumo_total'] > zona['limite_kwh']:
            zona['estado'] = 'ALERTA'
        else:
            zona['estado'] = 'NORMAL'
    
    return zonas

def obtener_zona_por_id(zona_id):
    """
    Busca una zona por su ID
    Retorna la zona o None si no existe
    """
    zonas = obtener_zonas()
    for zona in zonas:
        if zona['id'] == zona_id:
            return zona
    return None
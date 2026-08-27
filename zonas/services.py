import json
from django.conf import settings

def cargar_json(nombre_archivo):
    """Carga un archivo JSON desde la carpeta data/"""
    ruta = settings.BASE_DIR / "data" / nombre_archivo
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)

def cargar_zonas():
    """Carga el archivo zonas.json"""
    return cargar_json("zonas.json")

def cargar_categorias():
    """Carga el archivo categorias.json"""
    return cargar_json("categorias.json")

def cargar_dispositivos():
    """Carga el archivo dispositivos.json"""
    return cargar_json("dispositivos.json")
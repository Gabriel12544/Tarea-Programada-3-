"""Módulo de archivos: guarda y carga el árbol de decisión en un archivo JSON."""
import os
import json
from arbol import Nodo, ArbolDecision, arbolPorDefecto

CARPETA = os.path.dirname(os.path.abspath(__file__))
PATH_ARBOL = os.path.join(CARPETA, "Arbol.txt")


# === INICIO Manejo de archivos ===
class GestorArchivo:
    def guardar(self, arbol, ruta):
        """
        Funcionalidad: Guarda el árbol completo en un archivo JSON
        Entrada: arbol (ArbolDecision), ruta (ruta del archivo)
        Salida: Ninguna
        write utiliza json.dump para convertir el diccionario en texto y guardarlo en el archivo
        ensure_asscii=False permite que se guarden caracteres especiales como acentos y ñ
        indent=2 hace que el archivo sea más legible al agregar sangría
        """
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(arbol.raiz.aDiccionario(), archivo, ensure_ascii=False, indent=2)

    def cargar(self, ruta):
        """
        Funcionalidad: Lee un árbol guardado en un archivo JSON y valida que se pueda reconstruir
        Entrada: ruta (ruta del archivo)
        Salida: ArbolDecision; lanza ValueError con un mensaje claro si el archivo
                no existe, no se puede leer, está vacío o tiene un formato incorrecto
        """
        if not os.path.exists(ruta):
            raise ValueError("El archivo seleccionado no existe.")
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                contenido = archivo.read()
        except (OSError, UnicodeDecodeError):
            raise ValueError("No se pudo leer el archivo.")
        if contenido.strip() == "":
            raise ValueError("El archivo está vacío.")
        try:
            datos = json.loads(contenido)
            nuevaRaiz = Nodo("")
            nuevaRaiz.desdeDiccionario(datos)
        except (ValueError, KeyError, TypeError):
            raise ValueError("El archivo está dañado o tiene un formato incorrecto.")
        return ArbolDecision(nuevaRaiz)
# === FIN Manejo de archivos ===


def cargarArbol(gestor):
    """
    Funcionalidad: Carga el árbol guardado si existe; si no existe o falla,
                   crea el árbol por defecto
    Entrada: gestor (GestorArchivo)
    Salida: Tupla (ArbolDecision, texto del error o cadena vacía si no hubo error)
    """
    if os.path.exists(PATH_ARBOL):
        try:
            return gestor.cargar(PATH_ARBOL), ""
        except ValueError as error:
            return arbolPorDefecto(), str(error)
    return arbolPorDefecto(), ""

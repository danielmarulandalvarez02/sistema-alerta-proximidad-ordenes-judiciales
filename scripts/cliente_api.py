"""
Cliente HTTP mínimo para la API (solo biblioteca estándar de Python).
Lo usan cargar_datos_prueba.py y pruebas_integracion.py.
"""

import json
import os
import urllib.error
import urllib.request

API_BASE = os.getenv("API_BASE_URL", "http://127.0.0.1:5000/api").rstrip("/")


def solicitar(metodo, ruta, cuerpo=None, base=None, tiempo=8):
    """Devuelve (codigo_http, datos_json). codigo 0 = sin conexión."""
    url = (base or API_BASE) + ruta
    datos = None
    cabeceras = {}

    if cuerpo is not None:
        datos = json.dumps(cuerpo).encode("utf-8")
        cabeceras["Content-Type"] = "application/json"

    peticion = urllib.request.Request(url, data=datos, method=metodo, headers=cabeceras)

    try:
        with urllib.request.urlopen(peticion, timeout=tiempo) as respuesta:
            return respuesta.status, _leer_json(respuesta)
    except urllib.error.HTTPError as error:
        return error.code, _leer_json(error)
    except (urllib.error.URLError, OSError) as error:
        return 0, {"error": f"Sin conexión: {error}"}


def _leer_json(respuesta):
    try:
        return json.loads(respuesta.read().decode("utf-8"))
    except Exception:
        return None

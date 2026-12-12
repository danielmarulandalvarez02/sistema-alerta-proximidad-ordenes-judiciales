
import requests

BASE_URL = "http://127.0.0.1:5000/api/ubicaciones"

# Persona restringida de prueba creada en SCRUM-14
persona_id = 1

datos = {
    "persona_id": persona_id,
    "latitud": 12.3456,
    "longitud": -45.6789,
    "fecha_hora": "2026-12-12T10:30:00"
}

print("\n=== PRUEBAS SCRUM-22 ===")

# 1. Registrar ubicación
respuesta = requests.post(BASE_URL, json=datos)
print("\n1. Registrar ubicación:", respuesta.status_code)
print(respuesta.json())
assert respuesta.status_code == 201, "Falló el registro"

ubicacion_id = respuesta.json()["id"]

# 2. Consultar ubicación registrada
respuesta = requests.get(f"{BASE_URL}/{ubicacion_id}")
print("\n2. Consultar ubicación:", respuesta.status_code)
print(respuesta.json())
assert respuesta.status_code == 200, "Falló la consulta"

ubicacion = respuesta.json()
assert ubicacion["persona_id"] == persona_id
assert ubicacion["latitud"] == datos["latitud"]
assert ubicacion["longitud"] == datos["longitud"]
assert ubicacion["fecha_hora"] == datos["fecha_hora"]

# 3. Rechazar latitud fuera del rango
datos_invalidos = datos.copy()
datos_invalidos["latitud"] = 95

respuesta = requests.post(BASE_URL, json=datos_invalidos)
print("\n3. Latitud inválida:", respuesta.status_code)
assert respuesta.status_code == 400

# 4. Rechazar longitud fuera del rango
datos_invalidos = datos.copy()
datos_invalidos["longitud"] = -200

respuesta = requests.post(BASE_URL, json=datos_invalidos)
print("\n4. Longitud inválida:", respuesta.status_code)
assert respuesta.status_code == 400

# 5. Rechazar fecha y hora faltantes
datos_incompletos = datos.copy()
del datos_incompletos["fecha_hora"]

respuesta = requests.post(BASE_URL, json=datos_incompletos)
print("\n5. Fecha y hora faltantes:", respuesta.status_code)
assert respuesta.status_code == 400

# 6. Rechazar coordenadas no numéricas
datos_invalidos = datos.copy()
datos_invalidos["latitud"] = "abc"

respuesta = requests.post(BASE_URL, json=datos_invalidos)
print("\n6. Coordenada no numérica:", respuesta.status_code)
assert respuesta.status_code == 400

# 7. Rechazar persona inexistente
datos_invalidos = datos.copy()
datos_invalidos["persona_id"] = 99999

respuesta = requests.post(BASE_URL, json=datos_invalidos)
print("\n7. Persona inexistente:", respuesta.status_code)
assert respuesta.status_code == 404

# 8. Consultar todas las ubicaciones
respuesta = requests.get(BASE_URL)
print("\n8. Consultar todas las ubicaciones:", respuesta.status_code)
assert respuesta.status_code == 200
assert any(u["id"] == ubicacion_id for u in respuesta.json())

print("\nTODAS LAS PRUEBAS DE SCRUM-22 FUERON EXITOSAS")

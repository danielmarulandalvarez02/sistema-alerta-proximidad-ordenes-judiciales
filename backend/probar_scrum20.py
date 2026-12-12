
import requests

BASE = "http://127.0.0.1:5000/api"

print("\nPRUEBA 1: Registrar zona válida")
datos = {
    "nombre": "Zona de protección ficticia",
    "orden_id": 1,
    "latitud": 5.0689,
    "longitud": -75.5174
}

respuesta = requests.post(
    f"{BASE}/zonas",
    json=datos
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 201

zona_id = respuesta.json()["id"]

print("\nPRUEBA 2: Consultar zona registrada")
respuesta = requests.get(f"{BASE}/zonas/{zona_id}")
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200
assert respuesta.json()["orden_id"] == 1
assert respuesta.json()["latitud"] == 5.0689
assert respuesta.json()["longitud"] == -75.5174

print("\nPRUEBA 3: Rechazar latitud inválida")
datos_invalidos = datos.copy()
datos_invalidos["latitud"] = 95

respuesta = requests.post(f"{BASE}/zonas", json=datos_invalidos)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 4: Rechazar longitud inválida")
datos_invalidos = datos.copy()
datos_invalidos["longitud"] = -200

respuesta = requests.post(f"{BASE}/zonas", json=datos_invalidos)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 5: Rechazar coordenadas incompletas")
datos_invalidos = datos.copy()
del datos_invalidos["latitud"]

respuesta = requests.post(f"{BASE}/zonas", json=datos_invalidos)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 6: Rechazar orden inexistente")
datos_invalidos = datos.copy()
datos_invalidos["orden_id"] = 99999

respuesta = requests.post(f"{BASE}/zonas", json=datos_invalidos)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 404

print("\nPRUEBA 7: Consultar zonas registradas")
respuesta = requests.get(f"{BASE}/zonas")
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200
assert any(zona["id"] == zona_id for zona in respuesta.json())

print("\nTODAS LAS PRUEBAS DE SCRUM-20 FUERON EXITOSAS")

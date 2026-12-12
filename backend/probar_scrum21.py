
import requests

BASE = "http://127.0.0.1:5000/api"

zona_id = 2

print("\nPRUEBA 1: Configurar distancia de 100 metros")
respuesta = requests.put(
    f"{BASE}/zonas/{zona_id}/distancia",
    json={"distancia_metros": 100}
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200
assert respuesta.json()["distancia_metros"] == 100

print("\nPRUEBA 2: Consultar distancia")
respuesta = requests.get(
    f"{BASE}/zonas/{zona_id}/distancia"
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200
assert respuesta.json()["distancia_metros"] == 100

print("\nPRUEBA 3: Actualizar distancia a 500 metros")
respuesta = requests.put(
    f"{BASE}/zonas/{zona_id}/distancia",
    json={"distancia_metros": 500}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 200

respuesta = requests.get(
    f"{BASE}/zonas/{zona_id}/distancia"
)
assert respuesta.json()["distancia_metros"] == 500

print("\nPRUEBA 4: Rechazar distancia negativa")
respuesta = requests.put(
    f"{BASE}/zonas/{zona_id}/distancia",
    json={"distancia_metros": -50}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 5: Rechazar distancia cero")
respuesta = requests.put(
    f"{BASE}/zonas/{zona_id}/distancia",
    json={"distancia_metros": 0}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 6: Rechazar valor no numérico")
respuesta = requests.put(
    f"{BASE}/zonas/{zona_id}/distancia",
    json={"distancia_metros": "cien"}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 7: Rechazar zona inexistente")
respuesta = requests.put(
    f"{BASE}/zonas/99999/distancia",
    json={"distancia_metros": 100}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 404

print("\nPRUEBA 8: Verificar que la distancia persiste")
respuesta = requests.get(
    f"{BASE}/zonas/{zona_id}/distancia"
)
print("Resultado final:", respuesta.json())
assert respuesta.status_code == 200
assert respuesta.json()["distancia_metros"] == 500

print("\nTODAS LAS PRUEBAS DE SCRUM-21 FUERON EXITOSAS")

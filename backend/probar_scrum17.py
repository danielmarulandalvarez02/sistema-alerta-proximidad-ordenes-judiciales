
import requests

BASE = "http://127.0.0.1:5000/api"

print("\nPRUEBA 1: Consultar la orden existente")
respuesta = requests.get(f"{BASE}/ordenes")
print("Código:", respuesta.status_code)
assert respuesta.status_code == 200
assert respuesta.json(), "No existen órdenes para actualizar"

orden = respuesta.json()[0]
orden_id = orden["id"]

datos_actualizados = {
    "codigo": orden["codigo"],
    "persona_protegida_id": 1,
    "persona_restringida_id": 1,
    "fecha_inicio": "2026-12-15",
    "fecha_fin": "2027-12-15"
}

print("\nPRUEBA 2: Actualizar orden")
respuesta = requests.put(
    f"{BASE}/ordenes/{orden_id}",
    json=datos_actualizados
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200

print("\nPRUEBA 3: Verificar los cambios")
respuesta = requests.get(f"{BASE}/ordenes/{orden_id}")
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200
assert respuesta.json()["fecha_inicio"] == "2026-12-15"
assert respuesta.json()["fecha_fin"] == "2027-12-15"
assert respuesta.json()["estado"] == "ACTIVA"

print("\nPRUEBA 4: Rechazar una orden inexistente")
respuesta = requests.put(
    f"{BASE}/ordenes/99999",
    json=datos_actualizados
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 404

print("\nPRUEBA 5: Rechazar fechas invertidas")
datos_invalidos = datos_actualizados.copy()
datos_invalidos["fecha_inicio"] = "2027-12-15"
datos_invalidos["fecha_fin"] = "2026-12-15"

respuesta = requests.put(
    f"{BASE}/ordenes/{orden_id}",
    json=datos_invalidos
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 400

print("\nTODAS LAS PRUEBAS DE SCRUM-17 FUERON EXITOSAS")

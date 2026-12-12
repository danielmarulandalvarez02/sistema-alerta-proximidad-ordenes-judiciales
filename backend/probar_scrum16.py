
import uuid
import requests

BASE = "http://127.0.0.1:5000/api"

# Obtener los registros ficticios creados anteriormente
protegidas = requests.get(
    f"{BASE}/personas-protegidas"
).json()

restringidas = requests.get(
    f"{BASE}/personas-restringidas"
).json()

assert protegidas, "No hay personas protegidas registradas"
assert restringidas, "No hay personas restringidas registradas"

codigo = "ORD-" + uuid.uuid4().hex[:8].upper()

orden = {
    "codigo": codigo,
    "persona_protegida_id": protegidas[0]["id"],
    "persona_restringida_id": restringidas[0]["id"],
    "fecha_inicio": "2026-12-12",
    "fecha_fin": "2027-12-12"
}

print("\nPRUEBA 1: Crear orden correctamente")
respuesta = requests.post(f"{BASE}/ordenes", json=orden)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 201

orden_id = respuesta.json()["id"]

print("\nPRUEBA 2: Rechazar código duplicado")
respuesta = requests.post(f"{BASE}/ordenes", json=orden)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 409

print("\nPRUEBA 3: Rechazar personas inexistentes")
orden_invalida = orden.copy()
orden_invalida["codigo"] = "ORD-" + uuid.uuid4().hex[:8].upper()
orden_invalida["persona_protegida_id"] = 99999

respuesta = requests.post(f"{BASE}/ordenes", json=orden_invalida)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 404

print("\nPRUEBA 4: Rechazar fechas invertidas")
orden_invalida = orden.copy()
orden_invalida["codigo"] = "ORD-" + uuid.uuid4().hex[:8].upper()
orden_invalida["fecha_inicio"] = "2027-12-12"
orden_invalida["fecha_fin"] = "2026-12-12"

respuesta = requests.post(f"{BASE}/ordenes", json=orden_invalida)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 400

print("\nPRUEBA 5: Consultar la orden creada")
respuesta = requests.get(f"{BASE}/ordenes/{orden_id}")
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200
assert respuesta.json()["codigo"] == codigo
assert respuesta.json()["estado"] == "ACTIVA"

print("\nTODAS LAS PRUEBAS DE SCRUM-16 FUERON EXITOSAS")

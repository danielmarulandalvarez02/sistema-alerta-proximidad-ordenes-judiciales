
import requests
import sqlite3

from app.database import RUTA_BD

BASE = "http://127.0.0.1:5000/api"

print("\nPRUEBA 1: Consultar órdenes")
respuesta = requests.get(f"{BASE}/ordenes")
print("Código:", respuesta.status_code)
assert respuesta.status_code == 200

ordenes = respuesta.json()
assert ordenes, "No existen órdenes para probar"

orden = ordenes[0]
orden_id = orden["id"]

print("\nPRUEBA 2: Preparar orden en estado ACTIVA")
if orden["estado"] != "ACTIVA":
    respuesta = requests.patch(
        f"{BASE}/ordenes/{orden_id}/estado",
        json={"estado": "ACTIVA"}
    )
    print("Código:", respuesta.status_code)
    print("Resultado:", respuesta.json())
    assert respuesta.status_code == 200

print("\nPRUEBA 3: Cambiar estado a SUSPENDIDA")
respuesta = requests.patch(
    f"{BASE}/ordenes/{orden_id}/estado",
    json={"estado": "SUSPENDIDA"}
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())

assert respuesta.status_code == 200
assert respuesta.json()["estado_actual"] == "SUSPENDIDA"

print("\nPRUEBA 4: Consultar estado actualizado")
respuesta = requests.get(f"{BASE}/ordenes/{orden_id}")
print("Resultado:", respuesta.json())

assert respuesta.status_code == 200
assert respuesta.json()["estado"] == "SUSPENDIDA"

print("\nPRUEBA 5: Rechazar estado no permitido")
respuesta = requests.patch(
    f"{BASE}/ordenes/{orden_id}/estado",
    json={"estado": "OTRO"}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 6: Rechazar orden inexistente")
respuesta = requests.patch(
    f"{BASE}/ordenes/99999/estado",
    json={"estado": "ACTIVA"}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 404

print("\nPRUEBA 7: Verificar historial")
conexion = sqlite3.connect(RUTA_BD)

historial = conexion.execute(
    """
    SELECT descripcion
    FROM historial_ordenes
    WHERE orden_id = ?
    """,
    (orden_id,)
).fetchall()

conexion.close()

print("Historial:", historial)

assert any(
    "ACTIVA a SUSPENDIDA" in fila[0]
    for fila in historial
), "No se encontró el cambio de ACTIVA a SUSPENDIDA"

print("\nTODAS LAS PRUEBAS DE SCRUM-18 FUERON EXITOSAS")

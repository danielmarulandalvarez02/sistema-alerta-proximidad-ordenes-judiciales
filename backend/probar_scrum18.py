import requests

BASE = "http://127.0.0.1:5000/api"

print("\nPRUEBA 1: Consultar orden")
respuesta = requests.get(f"{BASE}/ordenes/1")
print("Código:", respuesta.status_code)
assert respuesta.status_code == 200

print("\nPRUEBA 2: Cambiar estado a SUSPENDIDA")
respuesta = requests.patch(
    f"{BASE}/ordenes/1/estado",
    json={"estado": "SUSPENDIDA"}
)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200
assert respuesta.json()["estado_actual"] == "SUSPENDIDA"

print("\nPRUEBA 3: Consultar estado actualizado")
respuesta = requests.get(f"{BASE}/ordenes/1")
print("Resultado:", respuesta.json())
assert respuesta.json()["estado"] == "SUSPENDIDA"

print("\nPRUEBA 4: Rechazar estado no permitido")
respuesta = requests.patch(
    f"{BASE}/ordenes/1/estado",
    json={"estado": "OTRO"}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 400

print("\nPRUEBA 5: Rechazar orden inexistente")
respuesta = requests.patch(
    f"{BASE}/ordenes/99999/estado",
    json={"estado": "ACTIVA"}
)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 404

print("\nPRUEBA 6: Verificar historial")
import sqlite3
from app.database import RUTA_BD

conexion = sqlite3.connect(RUTA_BD)
historial = conexion.execute(
    "SELECT descripcion FROM historial_ordenes WHERE orden_id = 1"
).fetchall()
conexion.close()

print("Historial:", historial)
assert any("ACTIVA a SUSPENDIDA" in fila[0] for fila in historial)

print("\nTODAS LAS PRUEBAS DE SCRUM-18 FUERON EXITOSAS")

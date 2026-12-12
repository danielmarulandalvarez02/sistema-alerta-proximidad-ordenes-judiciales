
import uuid
import requests

URL = "http://127.0.0.1:5000/api/personas-protegidas"

identificacion = "SIM-" + uuid.uuid4().hex[:8].upper()

persona = {
    "identificacion": identificacion,
    "nombres": "Persona",
    "apellidos": "Ficticia"
}

print("\nPRUEBA 1: Registrar persona")
respuesta = requests.post(URL, json=persona)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 201, "Falló el registro"

persona_id = respuesta.json()["id"]

print("\nPRUEBA 2: Rechazar identificación duplicada")
respuesta = requests.post(URL, json=persona)
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 409, "No rechazó el duplicado"

print("\nPRUEBA 3: Consultar todas las personas")
respuesta = requests.get(URL)
print("Código:", respuesta.status_code)
assert respuesta.status_code == 200
assert any(p["id"] == persona_id for p in respuesta.json())
print("Persona encontrada en el listado.")

print("\nPRUEBA 4: Consultar una persona")
respuesta = requests.get(f"{URL}/{persona_id}")
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 200

print("\nPRUEBA 5: Rechazar datos incompletos")
respuesta = requests.post(URL, json={
    "identificacion": "SIM-INCOMPLETA",
    "nombres": "Persona"
})
print("Código:", respuesta.status_code)
print("Resultado:", respuesta.json())
assert respuesta.status_code == 400

print("\nTODAS LAS PRUEBAS DE SCRUM-13 FUERON EXITOSAS")


from dataclasses import dataclass
from typing import Optional


@dataclass
class PersonaProtegida:
    identificador: str
    nombre: str
    apellido: str


class RegistroPersonasProtegidas:
    def __init__(self):
        self.personas = {}

    def registrar(self, persona: PersonaProtegida):
        if not persona.identificador or not persona.nombre or not persona.apellido:
            raise ValueError("Faltan datos obligatorios.")

        if persona.identificador in self.personas:
            raise ValueError("El identificador ya está registrado.")

        self.personas[persona.identificador] = persona

    def consultar(self, identificador: str) -> Optional[PersonaProtegida]:
        return self.personas.get(identificador)


def test_registrar_persona_con_datos_validos():
    registro = RegistroPersonasProtegidas()
    persona = PersonaProtegida("TEST-001", "Laura", "Prueba")

    registro.registrar(persona)

    assert registro.consultar("TEST-001") == persona


def test_rechazar_identificador_duplicado():
    registro = RegistroPersonasProtegidas()
    persona = PersonaProtegida("TEST-001", "Laura", "Prueba")

    registro.registrar(persona)

    try:
        registro.registrar(persona)
        assert False, "Debió rechazar el identificador duplicado."
    except ValueError as error:
        assert str(error) == "El identificador ya está registrado."


def test_rechazar_informacion_incompleta():
    registro = RegistroPersonasProtegidas()
    persona = PersonaProtegida("TEST-002", "", "Prueba")

    try:
        registro.registrar(persona)
        assert False, "Debió rechazar los datos incompletos."
    except ValueError as error:
        assert str(error) == "Faltan datos obligatorios."


def test_consultar_persona_registrada():
    registro = RegistroPersonasProtegidas()
    persona = PersonaProtegida("TEST-003", "Ana", "Ejemplo")

    registro.registrar(persona)

    resultado = registro.consultar("TEST-003")

    assert resultado is not None
    assert resultado.nombre == "Ana"
    assert resultado.apellido == "Ejemplo"

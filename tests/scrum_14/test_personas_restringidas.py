
from dataclasses import dataclass
from typing import Optional


@dataclass
class PersonaRestringida:
    identificador: str
    nombre: str
    apellido: str


class RegistroPersonasRestringidas:
    def __init__(self):
        self.personas = {}

    def registrar(self, persona: PersonaRestringida):
        if not persona.identificador or not persona.nombre or not persona.apellido:
            raise ValueError("Faltan datos obligatorios.")

        if persona.identificador in self.personas:
            raise ValueError("El identificador ya está registrado.")

        self.personas[persona.identificador] = persona

    def consultar(self, identificador: str) -> Optional[PersonaRestringida]:
        return self.personas.get(identificador)


def test_registrar_persona_restringida_valida():
    registro = RegistroPersonasRestringidas()
    persona = PersonaRestringida("TEST-R001", "Carlos", "Ejemplo")

    registro.registrar(persona)

    assert registro.consultar("TEST-R001") == persona


def test_rechazar_persona_restringida_con_datos_incompletos():
    registro = RegistroPersonasRestringidas()
    persona = PersonaRestringida("TEST-R002", "", "Ejemplo")

    try:
        registro.registrar(persona)
        assert False, "Debió rechazar los datos incompletos."
    except ValueError as error:
        assert str(error) == "Faltan datos obligatorios."


def test_consultar_persona_restringida_registrada():
    registro = RegistroPersonasRestringidas()
    persona = PersonaRestringida("TEST-R003", "Pedro", "Prueba")

    registro.registrar(persona)

    resultado = registro.consultar("TEST-R003")

    assert resultado is not None
    assert resultado.nombre == "Pedro"


def test_rechazar_identificador_duplicado():
    registro = RegistroPersonasRestringidas()
    persona = PersonaRestringida("TEST-R004", "Ana", "Prueba")

    registro.registrar(persona)

    try:
        registro.registrar(persona)
        assert False, "Debió rechazar el identificador duplicado."
    except ValueError as error:
        assert str(error) == "El identificador ya está registrado."


def test_aceptar_datos_ficticios():
    registro = RegistroPersonasRestringidas()
    persona = PersonaRestringida("TEST-R005", "Persona", "Simulada")

    registro.registrar(persona)

    assert registro.consultar("TEST-R005") == persona


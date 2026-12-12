import pytest
from unittest.mock import Mock

from validaciones import (
    verificar_codigo_respuesta,
    verificar_respuesta_json,
    verificar_campo_presente,
)


def test_aceptar_codigo_http_correcto():
    respuesta = Mock()
    respuesta.status_code = 200

    verificar_codigo_respuesta(respuesta, 200)


def test_rechazar_codigo_http_incorrecto():
    respuesta = Mock()
    respuesta.status_code = 404

    with pytest.raises(AssertionError):
        verificar_codigo_respuesta(respuesta, 200)


def test_aceptar_respuesta_json_valida():
    respuesta = Mock()
    respuesta.json.return_value = {"id": "TEST-001"}

    datos = verificar_respuesta_json(respuesta)

    assert datos["id"] == "TEST-001"


def test_rechazar_respuesta_json_invalida():
    respuesta = Mock()
    respuesta.json.side_effect = ValueError

    with pytest.raises(AssertionError):
        verificar_respuesta_json(respuesta)


def test_verificar_campo_presente():
    datos = {"id": "TEST-001", "estado": "activo"}

    verificar_campo_presente(datos, "estado")


def test_rechazar_campo_ausente():
    datos = {"id": "TEST-001"}

    with pytest.raises(AssertionError):
        verificar_campo_presente(datos, "estado")
import pytest

from persistencia import verificar_datos_persistidos


def test_aceptar_datos_persistidos_iguales():
    registrados = {
        "identificador": "TEST-001",
        "estado": "activo"
    }

    consultados = {
        "identificador": "TEST-001",
        "estado": "activo"
    }

    verificar_datos_persistidos(registrados, consultados)


def test_rechazar_datos_que_cambiaron():
    registrados = {
        "identificador": "TEST-001",
        "estado": "activo"
    }

    consultados = {
        "identificador": "TEST-001",
        "estado": "inactivo"
    }

    with pytest.raises(AssertionError):
        verificar_datos_persistidos(registrados, consultados)


def test_rechazar_datos_que_no_aparecen_en_consulta():
    registrados = {
        "identificador": "TEST-001",
        "estado": "activo"
    }

    consultados = {
        "identificador": "TEST-001"
    }

    with pytest.raises(AssertionError):
        verificar_datos_persistidos(registrados, consultados)


def test_verificar_solamente_campos_seleccionados():
    registrados = {
        "identificador": "TEST-001",
        "estado": "activo",
        "fecha_actualizacion": "2026-12-11"
    }

    consultados = {
        "identificador": "TEST-001",
        "estado": "activo",
        "fecha_actualizacion": "2026-12-12"
    }

    verificar_datos_persistidos(
        registrados,
        consultados,
        ["identificador", "estado"]
    )
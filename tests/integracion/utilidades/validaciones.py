def verificar_codigo_respuesta(respuesta, codigo_esperado):
    """
    Comprueba que la respuesta de una API tenga el código HTTP esperado.
    """
    assert respuesta.status_code == codigo_esperado, (
        f"Se esperaba el código HTTP {codigo_esperado}, "
        f"pero se recibió {respuesta.status_code}."
    )


def verificar_respuesta_json(respuesta):
    """
    Comprueba que la respuesta de la API contenga JSON válido.
    """
    try:
        return respuesta.json()
    except ValueError:
        raise AssertionError(
            "La respuesta de la API no contiene un JSON válido."
        )


def verificar_campo_presente(datos, campo):
    """
    Comprueba que un campo esperado exista en una respuesta JSON.
    """
    assert campo in datos, (
        f"No se encontró el campo esperado: {campo}."
    )
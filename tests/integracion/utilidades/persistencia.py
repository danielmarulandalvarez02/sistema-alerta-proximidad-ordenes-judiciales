def verificar_datos_persistidos(
    datos_registrados,
    datos_consultados,
    campos_a_verificar=None
):
    """
    Comprueba que los datos consultados coincidan
    con los datos que fueron registrados.
    """

    if campos_a_verificar is None:
        campos_a_verificar = datos_registrados.keys()

    for campo in campos_a_verificar:
        assert campo in datos_registrados, (
            f"El campo {campo} no estaba en los datos registrados."
        )

        assert campo in datos_consultados, (
            f"El campo {campo} no aparece en los datos consultados."
        )

        assert datos_registrados[campo] == datos_consultados[campo], (
            f"El campo {campo} cambió después del registro."
        )
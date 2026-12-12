def verificar_coordenadas(latitud, longitud):
    """
    Verifica que la latitud y longitud estén
    dentro de los límites geográficos válidos.
    """

    if not isinstance(latitud, (int, float)):
        raise AssertionError("La latitud debe ser numérica.")

    if not isinstance(longitud, (int, float)):
        raise AssertionError("La longitud debe ser numérica.")

    if not -90 <= latitud <= 90:
        raise AssertionError("La latitud debe estar entre -90 y 90.")

    if not -180 <= longitud <= 180:
        raise AssertionError("La longitud debe estar entre -180 y 180.")

    return True
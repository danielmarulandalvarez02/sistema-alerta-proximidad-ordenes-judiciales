import pytest

from coordenadas import verificar_coordenadas


def test_aceptar_coordenadas_validas():
    assert verificar_coordenadas(5.07, -75.52) is True


def test_aceptar_limites_geograficos():
    assert verificar_coordenadas(90, 180) is True
    assert verificar_coordenadas(-90, -180) is True


def test_rechazar_latitud_fuera_de_rango():
    with pytest.raises(AssertionError):
        verificar_coordenadas(91, -75.52)


def test_rechazar_longitud_fuera_de_rango():
    with pytest.raises(AssertionError):
        verificar_coordenadas(5.07, 181)


def test_rechazar_coordenadas_no_numericas():
    with pytest.raises(AssertionError):
        verificar_coordenadas("cinco", "-75.52")
from pathlib import Path


def test_configuracion_pytest_existe():
    archivo = Path("pytest.ini")

    assert archivo.exists()


def test_configuracion_pytest_tiene_ruta_de_pruebas():
    contenido = Path("pytest.ini").read_text(encoding="utf-8")

    assert "testpaths = tests" in contenido
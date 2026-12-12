import os
import pytest


@pytest.fixture(scope="session")
def api_base_url():
    """
    Obtiene la dirección base de la API desde una variable de entorno.
    No establece una dirección ficticia ni presupone un endpoint.
    """
    url = os.getenv("API_BASE_URL")

    if not url:
        pytest.skip(
            "Pruebas de integración pendientes: "
            "la API todavía no está configurada."
        )

    return url.rstrip("/")
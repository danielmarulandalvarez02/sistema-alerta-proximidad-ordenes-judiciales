def test_api_base_url_configurada(api_base_url):
    """
    Verifica que la dirección base de la API esté configurada.
    No realiza peticiones ni presupone endpoints.
    """
    assert api_base_url.startswith(("http://", "https://"))
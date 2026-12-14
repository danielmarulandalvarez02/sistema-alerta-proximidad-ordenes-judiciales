"""
Pruebas de integración automáticas contra la API (las 13 pruebas de la guía del Integrante 3).

Uso (con el backend en ejecución):
    python scripts/pruebas_integracion.py

Para probar contra otro computador:
    Windows (PowerShell):  $env:API_BASE_URL="http://192.168.1.20:5000/api"; python scripts/pruebas_integracion.py
    Linux / macOS:         API_BASE_URL=http://192.168.1.20:5000/api python scripts/pruebas_integracion.py

Genera un reporte en docs/evidencias/pruebas-integracion-AAAAMMDD-HHMMSS.md
Usa solo datos ficticios con un sufijo único para no chocar con registros previos.
Las pruebas 10 y 11 verifican aquí los datos que consume el mapa; la comprobación
visual de los marcadores se hace en el frontend (ver docs/frontend-integrante-3.md).
"""

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cliente_api import API_BASE, solicitar  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
SUFIJO = datetime.now().strftime("%Y%m%d%H%M%S")
resultados = []
ctx = {}


def prueba(numero, nombre):
    def decorador(funcion):
        def ejecutar():
            detalles = []
            try:
                funcion(detalles)
                estado = "OK"
            except AssertionError as error:
                estado = "FALLA"
                detalles.append(f"Falla: {error}")
            except Exception as error:  # error inesperado del script
                estado = "ERROR"
                detalles.append(f"Error: {error!r}")
            resultados.append((numero, nombre, estado, detalles))
            marca = {"OK": "✔", "FALLA": "✘", "ERROR": "!"}[estado]
            print(f"{marca} {numero:>2}. {nombre}: {estado}")
            for d in detalles:
                print(f"       - {d}")
        return ejecutar
    return decorador


def esperar(codigo_obtenido, esperado, respuesta, detalles, descripcion):
    detalles.append(f"{descripcion} -> HTTP {codigo_obtenido} (esperado {esperado})")
    assert codigo_obtenido == esperado, f"{descripcion}: HTTP {codigo_obtenido}, respuesta {respuesta}"


@prueba(1, "Consultar personas protegidas y restringidas")
def p01(d):
    for tipo in ("protegidas", "restringidas"):
        c, r = solicitar("GET", f"/personas-{tipo}")
        esperar(c, 200, r, d, f"GET /personas-{tipo}")
        assert isinstance(r, list), "la respuesta debe ser una lista"
        d.append(f"{len(r)} persona(s) {tipo}")


@prueba(2, "Registrar una persona de prueba")
def p02(d):
    c, r = solicitar("POST", "/personas-protegidas", {
        "identificacion": f"FIC-IT-P-{SUFIJO}", "nombres": "Protegida", "apellidos": f"Prueba {SUFIJO}"})
    esperar(c, 201, r, d, "POST /personas-protegidas")
    ctx["protegida"] = r["id"]
    c, r = solicitar("POST", "/personas-restringidas", {
        "identificacion": f"FIC-IT-R-{SUFIJO}", "nombres": "Restringida", "apellidos": f"Prueba {SUFIJO}"})
    esperar(c, 201, r, d, "POST /personas-restringidas")
    ctx["restringida"] = r["id"]
    c, r = solicitar("POST", "/personas-protegidas", {
        "identificacion": f"FIC-IT-P-{SUFIJO}", "nombres": "Duplicada", "apellidos": "Prueba"})
    esperar(c, 409, r, d, "POST persona con identificación repetida")


@prueba(3, "Consultar las órdenes existentes")
def p03(d):
    c, r = solicitar("GET", "/ordenes")
    esperar(c, 200, r, d, "GET /ordenes")
    d.append(f"{len(r)} orden(es)")


@prueba(4, "Crear una orden utilizando personas registradas")
def p04(d):
    ctx["codigo"] = f"ORD-IT-{SUFIJO}"
    c, r = solicitar("POST", "/ordenes", {
        "codigo": ctx["codigo"],
        "persona_protegida_id": ctx["protegida"],
        "persona_restringida_id": ctx["restringida"],
        "fecha_inicio": "2026-12-13", "fecha_fin": "2027-06-13"})
    esperar(c, 201, r, d, "POST /ordenes")
    assert r["estado"] == "ACTIVA", "la orden nueva debe quedar ACTIVA"
    ctx["orden"] = r["id"]
    c, r = solicitar("GET", f"/ordenes/{ctx['orden']}")
    esperar(c, 200, r, d, "GET /ordenes/{id}")


@prueba(5, "Actualizar la información de una orden")
def p05(d):
    ctx["codigo"] = f"ORD-IT-{SUFIJO}-ACT"
    c, r = solicitar("PUT", f"/ordenes/{ctx['orden']}", {
        "codigo": ctx["codigo"],
        "persona_protegida_id": ctx["protegida"],
        "persona_restringida_id": ctx["restringida"],
        "fecha_inicio": "2026-12-13", "fecha_fin": "2027-12-13"})
    esperar(c, 200, r, d, "PUT /ordenes/{id}")
    c, r = solicitar("GET", f"/ordenes/{ctx['orden']}")
    assert r["fecha_fin"] == "2027-12-13" and r["codigo"] == ctx["codigo"], "los cambios no se guardaron"
    d.append("Cambios verificados con GET /ordenes/{id}")


@prueba(6, "Cambiar el estado de una orden")
def p06(d):
    c, r = solicitar("PATCH", f"/ordenes/{ctx['orden']}/estado", {"estado": "SUSPENDIDA"})
    esperar(c, 200, r, d, "PATCH estado -> SUSPENDIDA")
    c, r = solicitar("GET", f"/ordenes/{ctx['orden']}")
    assert r["estado"] == "SUSPENDIDA", "el estado no cambió"
    c, r = solicitar("PATCH", f"/ordenes/{ctx['orden']}/estado", {"estado": "ACTIVA"})
    esperar(c, 200, r, d, "PATCH estado -> ACTIVA")


@prueba(7, "Registrar una zona de protección")
def p07(d):
    ctx["zona_lat"], ctx["zona_lon"] = 5.0655, -75.5120
    c, r = solicitar("POST", "/zonas", {
        "nombre": f"Zona IT {SUFIJO}", "orden_id": ctx["orden"],
        "latitud": ctx["zona_lat"], "longitud": ctx["zona_lon"]})
    esperar(c, 201, r, d, "POST /zonas")
    ctx["zona"] = r["id"]


@prueba(8, "Configurar la distancia de alerta")
def p08(d):
    c, r = solicitar("PUT", f"/zonas/{ctx['zona']}/distancia", {"distancia_metros": 350})
    esperar(c, 200, r, d, "PUT /zonas/{id}/distancia")
    c, r = solicitar("GET", f"/zonas/{ctx['zona']}/distancia")
    esperar(c, 200, r, d, "GET /zonas/{id}/distancia")
    assert r["distancia_metros"] == 350, "la distancia guardada no coincide"


@prueba(9, "Registrar una ubicación simulada")
def p09(d):
    ctx["ubic_lat"], ctx["ubic_lon"] = 5.0671, -75.5101
    c, r = solicitar("POST", "/ubicaciones", {
        "persona_id": ctx["restringida"], "latitud": ctx["ubic_lat"],
        "longitud": ctx["ubic_lon"], "fecha_hora": "2026-12-13T10:30:00"})
    esperar(c, 201, r, d, "POST /ubicaciones")
    ctx["ubicacion"] = r["id"]


@prueba(10, "La ubicación aparece en los datos del mapa (GET /ubicaciones)")
def p10(d):
    c, r = solicitar("GET", "/ubicaciones")
    esperar(c, 200, r, d, "GET /ubicaciones")
    u = next((x for x in r if x["id"] == ctx["ubicacion"]), None)
    assert u is not None, "la ubicación registrada no aparece"
    for campo in ("id", "persona_id", "nombres", "apellidos", "latitud", "longitud", "fecha_hora"):
        assert campo in u, f"falta el campo {campo}"
    d.append("Campos requeridos por el mapa presentes")


@prueba(11, "La zona aparece en los datos del mapa (GET /zonas)")
def p11(d):
    c, r = solicitar("GET", "/zonas")
    esperar(c, 200, r, d, "GET /zonas")
    z = next((x for x in r if x["id"] == ctx["zona"]), None)
    assert z is not None, "la zona registrada no aparece"
    for campo in ("id", "nombre", "latitud", "longitud", "orden_id", "codigo_orden"):
        assert campo in z, f"falta el campo {campo}"
    d.append("Campos requeridos por el mapa presentes")


@prueba(12, "Los datos mostrados corresponden a los almacenados")
def p12(d):
    _, ubic = solicitar("GET", f"/ubicaciones/{ctx['ubicacion']}")
    assert (ubic["latitud"], ubic["longitud"]) == (ctx["ubic_lat"], ctx["ubic_lon"]), "coordenadas de la ubicación distintas"
    assert ubic["persona_id"] == ctx["restringida"], "persona de la ubicación distinta"
    _, zona = solicitar("GET", f"/zonas/{ctx['zona']}")
    assert (zona["latitud"], zona["longitud"]) == (ctx["zona_lat"], ctx["zona_lon"]), "coordenadas de la zona distintas"
    assert zona["codigo_orden"] == ctx["codigo"], "la zona no está asociada a la orden correcta"
    d.append("Coordenadas, persona y orden coinciden con lo registrado")


@prueba(13, "Manejo de errores: datos inválidos y API sin respuesta")
def p13(d):
    casos = [
        ("POST", "/personas-protegidas", {"identificacion": "", "nombres": "X", "apellidos": "Y"}, 400, "persona sin identificación"),
        ("POST", "/ordenes", {"codigo": "X", "persona_protegida_id": "1", "persona_restringida_id": 1,
                              "fecha_inicio": "2026-01-01", "fecha_fin": "2026-02-01"}, 400, "orden con ID como texto"),
        ("POST", "/ordenes", {"codigo": f"ORD-IT-F-{SUFIJO}", "persona_protegida_id": ctx["protegida"],
                              "persona_restringida_id": ctx["restringida"],
                              "fecha_inicio": "2027-01-01", "fecha_fin": "2026-01-01"}, 400, "orden con fecha fin < inicio"),
        ("PATCH", f"/ordenes/{ctx['orden']}/estado", {"estado": "CANCELADA"}, 400, "estado no permitido"),
        ("PATCH", "/ordenes/999999/estado", {"estado": "ACTIVA"}, 404, "orden inexistente"),
        ("POST", "/zonas", {"nombre": "Z", "orden_id": ctx["orden"], "latitud": 95, "longitud": 0}, 400, "latitud fuera de rango"),
        ("PUT", f"/zonas/{ctx['zona']}/distancia", {"distancia_metros": 0}, 400, "distancia igual a cero"),
        ("POST", "/ubicaciones", {"persona_id": ctx["restringida"], "latitud": 5, "longitud": -75,
                                  "fecha_hora": "13/12/2026"}, 400, "fecha con formato inválido"),
        ("POST", "/ubicaciones", {"persona_id": 999999, "latitud": 5, "longitud": -75,
                                  "fecha_hora": "2026-12-13T10:00:00"}, 404, "persona restringida inexistente"),
    ]
    for metodo, ruta, cuerpo, esperado, descripcion in casos:
        c, r = solicitar(metodo, ruta, cuerpo)
        esperar(c, esperado, r, d, descripcion)

    c, r = solicitar("GET", "/estado", base="http://127.0.0.1:59999/api", tiempo=3)
    esperar(c, 0, r, d, "API sin respuesta (puerto cerrado) detectada sin bloquear")


def escribir_reporte():
    carpeta = RAIZ / "docs" / "evidencias"
    carpeta.mkdir(parents=True, exist_ok=True)
    archivo = carpeta / f"pruebas-integracion-{datetime.now():%Y%m%d-%H%M%S}.md"
    aprobadas = sum(1 for r in resultados if r[2] == "OK")

    lineas = [
        "# Resultado de pruebas de integración (automáticas)",
        "",
        f"- **Fecha:** {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"- **API probada:** {API_BASE}",
        f"- **Resultado:** {aprobadas} de {len(resultados)} pruebas aprobadas",
        "- **Datos:** ficticios, con sufijo único " + SUFIJO,
        "",
        "| # | Prueba | Resultado |",
        "|---|---|---|",
    ]
    lineas += [f"| {n} | {nombre} | {estado} |" for n, nombre, estado, _ in resultados]
    lineas += ["", "## Detalle", ""]
    for n, nombre, estado, detalles in resultados:
        lineas.append(f"### {n}. {nombre} — {estado}")
        lineas += [f"- {x}" for x in detalles]
        lineas.append("")
    archivo.write_text("\n".join(lineas), encoding="utf-8")
    return archivo, aprobadas


def main():
    print(f"Pruebas de integración contra {API_BASE}\n")
    c, r = solicitar("GET", "/estado")
    if c != 200:
        raise SystemExit(f"La API no responde en {API_BASE}: {r}\nInicia el backend con: python run.py")

    for funcion in (p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13):
        funcion()

    archivo, aprobadas = escribir_reporte()
    print(f"\n{aprobadas}/{len(resultados)} pruebas aprobadas.")
    print(f"Reporte: {archivo.relative_to(RAIZ)}")
    sys.exit(0 if aprobadas == len(resultados) else 1)


if __name__ == "__main__":
    main()

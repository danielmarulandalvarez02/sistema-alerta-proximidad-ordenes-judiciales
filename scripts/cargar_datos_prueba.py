"""
Carga datos FICTICIOS en el backend para demostrar el frontend y el mapa.

Uso (con el backend en ejecución):
    python scripts/cargar_datos_prueba.py

Se puede ejecutar varias veces: si un registro ya existe (409) se reutiliza.
Las coordenadas son puntos ficticios alrededor del punto de ejemplo de la
documentación del backend (5.0689, -75.5174).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cliente_api import API_BASE, solicitar  # noqa: E402

PROTEGIDAS = [
    ("FIC-P-001", "Ana Prueba", "Ficticia Uno"),
    ("FIC-P-002", "Laura Demo", "Ficticia Dos"),
]

RESTRINGIDAS = [
    ("FIC-R-001", "Carlos Prueba", "Ficticio Uno"),
    ("FIC-R-002", "Mario Demo", "Ficticio Dos"),
]

ORDENES = [
    # codigo, idx protegida, idx restringida, inicio, fin
    ("ORD-FIC-001", 0, 0, "2026-12-01", "2027-06-01"),
    ("ORD-FIC-002", 1, 1, "2026-12-10", "2027-12-10"),
]

ZONAS = [
    # nombre, idx orden, lat, lon, distancia en metros
    ("Zona ficticia – vivienda A", 0, 5.0689, -75.5174, 500),
    ("Zona ficticia – trabajo A", 0, 5.0560, -75.4905, 300),
    ("Zona ficticia – vivienda B", 1, 5.0702, -75.5050, 400),
]

UBICACIONES = [
    # idx restringida, lat, lon, fecha_hora
    (0, 5.0740, -75.5230, "2026-12-12T08:15:00"),
    (0, 5.0715, -75.5195, "2026-12-12T09:40:00"),
    (1, 5.0640, -75.4990, "2026-12-12T10:05:00"),
    (1, 5.0598, -75.4950, "2026-12-12T11:30:00"),
]


def buscar_id(lista, campo, valor):
    for item in lista:
        if item.get(campo) == valor:
            return item["id"]
    return None


def asegurar_personas(tipo, datos):
    ids = []
    for identificacion, nombres, apellidos in datos:
        codigo, r = solicitar("POST", f"/personas-{tipo}", {
            "identificacion": identificacion, "nombres": nombres, "apellidos": apellidos
        })
        if codigo == 201:
            ids.append(r["id"])
            print(f"  + persona {tipo[:-1]} {identificacion} (ID {r['id']})")
        elif codigo == 409:
            _, lista = solicitar("GET", f"/personas-{tipo}")
            ids.append(buscar_id(lista, "identificacion", identificacion))
            print(f"  = persona {tipo[:-1]} {identificacion} ya existía")
        else:
            raise SystemExit(f"Error registrando persona ({codigo}): {r}")
    return ids


def main():
    codigo, r = solicitar("GET", "/estado")
    if codigo != 200:
        raise SystemExit(f"No se pudo conectar con la API en {API_BASE}. ¿Está ejecutándose el backend? ({r})")

    print(f"API: {API_BASE}\nPersonas:")
    protegidas = asegurar_personas("protegidas", PROTEGIDAS)
    restringidas = asegurar_personas("restringidas", RESTRINGIDAS)

    print("Órdenes:")
    ordenes = []
    for cod, ip, ir, inicio, fin in ORDENES:
        codigo, r = solicitar("POST", "/ordenes", {
            "codigo": cod,
            "persona_protegida_id": protegidas[ip],
            "persona_restringida_id": restringidas[ir],
            "fecha_inicio": inicio,
            "fecha_fin": fin,
        })
        if codigo == 201:
            ordenes.append(r["id"])
            print(f"  + orden {cod} (ID {r['id']})")
        elif codigo == 409:
            _, lista = solicitar("GET", "/ordenes")
            ordenes.append(buscar_id(lista, "codigo", cod))
            print(f"  = orden {cod} ya existía")
        else:
            raise SystemExit(f"Error creando orden ({codigo}): {r}")

    print("Zonas y distancias:")
    _, zonas_existentes = solicitar("GET", "/zonas")
    for nombre, io, lat, lon, metros in ZONAS:
        zona_id = buscar_id(zonas_existentes, "nombre", nombre)
        if zona_id is None:
            codigo, r = solicitar("POST", "/zonas", {
                "nombre": nombre, "orden_id": ordenes[io], "latitud": lat, "longitud": lon
            })
            if codigo != 201:
                raise SystemExit(f"Error registrando zona ({codigo}): {r}")
            zona_id = r["id"]
            print(f"  + zona '{nombre}' (ID {zona_id})")
        else:
            print(f"  = zona '{nombre}' ya existía")
        codigo, r = solicitar("PUT", f"/zonas/{zona_id}/distancia", {"distancia_metros": metros})
        print(f"    distancia {metros} m -> HTTP {codigo}")

    print("Ubicaciones simuladas:")
    _, ubic_existentes = solicitar("GET", "/ubicaciones")
    existentes = {(u["persona_id"], u["fecha_hora"]) for u in ubic_existentes}
    for ir, lat, lon, fecha in UBICACIONES:
        persona = restringidas[ir]
        if (persona, fecha) in existentes:
            print(f"  = ubicación de persona {persona} en {fecha} ya existía")
            continue
        codigo, r = solicitar("POST", "/ubicaciones", {
            "persona_id": persona, "latitud": lat, "longitud": lon, "fecha_hora": fecha
        })
        if codigo != 201:
            raise SystemExit(f"Error registrando ubicación ({codigo}): {r}")
        print(f"  + ubicación ID {r['id']} (persona {persona})")

    print("\nDatos de prueba listos. Abre el frontend y revisa la sección Mapa.")


if __name__ == "__main__":
    main()

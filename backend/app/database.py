import sqlite3
from pathlib import Path

RUTA_BD = Path(__file__).resolve().parent.parent / "instance" / "alertas.db"


def obtener_conexion():
    RUTA_BD.parent.mkdir(parents=True, exist_ok=True)
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def inicializar_bd():
    conexion = obtener_conexion()

    conexion.executescript("""
        CREATE TABLE IF NOT EXISTS personas_protegidas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            identificacion TEXT NOT NULL UNIQUE,
            nombres TEXT NOT NULL,
            apellidos TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS personas_restringidas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            identificacion TEXT NOT NULL UNIQUE,
            nombres TEXT NOT NULL,
            apellidos TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS ordenes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            persona_protegida_id INTEGER NOT NULL,
            persona_restringida_id INTEGER NOT NULL,
            fecha_inicio TEXT NOT NULL,
            fecha_fin TEXT NOT NULL,
            estado TEXT NOT NULL DEFAULT 'ACTIVA',
            FOREIGN KEY (persona_protegida_id)
                REFERENCES personas_protegidas(id),
            FOREIGN KEY (persona_restringida_id)
                REFERENCES personas_restringidas(id)
        );

        CREATE TABLE IF NOT EXISTS historial_ordenes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            orden_id INTEGER NOT NULL,
            descripcion TEXT NOT NULL,
            fecha_cambio TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (orden_id) REFERENCES ordenes(id)
        );

        CREATE TABLE IF NOT EXISTS zonas_proteccion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            orden_id INTEGER NOT NULL,
            nombre TEXT NOT NULL,
            latitud REAL NOT NULL,
            longitud REAL NOT NULL,
            FOREIGN KEY (orden_id) REFERENCES ordenes(id)
        );

        CREATE TABLE IF NOT EXISTS distancias_alerta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            zona_id INTEGER NOT NULL UNIQUE,
            distancia_metros REAL NOT NULL CHECK (distancia_metros > 0),
            FOREIGN KEY (zona_id) REFERENCES zonas_proteccion(id)
        );

        CREATE TABLE IF NOT EXISTS ubicaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            persona_id INTEGER NOT NULL,
            latitud REAL NOT NULL,
            longitud REAL NOT NULL,
            fecha_hora TEXT NOT NULL
        );
    """)

    conexion.commit()
    conexion.close()

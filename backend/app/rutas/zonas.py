
from flask import Blueprint, jsonify, request

from ..database import obtener_conexion


zonas_bp = Blueprint(
    "zonas",
    __name__,
    url_prefix="/api/zonas"
)


@zonas_bp.route("", methods=["POST"])
def registrar_zona():

    datos = request.get_json(silent=True)

    if not datos:
        return jsonify({"error": "Debe enviar los datos de la zona"}), 400

    nombre = datos.get("nombre")
    orden_id = datos.get("orden_id")
    latitud = datos.get("latitud")
    longitud = datos.get("longitud")

    if not isinstance(nombre, str) or not nombre.strip():
        return jsonify({"error": "El nombre es obligatorio"}), 400

    if isinstance(orden_id, bool) or not isinstance(orden_id, int):
        return jsonify({"error": "El ID de la orden debe ser un entero"}), 400

    try:
        if isinstance(latitud, bool) or isinstance(longitud, bool):
            raise ValueError

        latitud = float(latitud)
        longitud = float(longitud)

    except (TypeError, ValueError):
        return jsonify({"error": "Las coordenadas deben ser numéricas"}), 400

    if not (-90 <= latitud <= 90):
        return jsonify({"error": "Latitud fuera del rango válido"}), 400

    if not (-180 <= longitud <= 180):
        return jsonify({"error": "Longitud fuera del rango válido"}), 400

    conexion = obtener_conexion()

    try:
        orden = conexion.execute(
            "SELECT id FROM ordenes WHERE id = ?",
            (orden_id,)
        ).fetchone()

        if orden is None:
            return jsonify({"error": "La orden no existe"}), 404

        cursor = conexion.execute(
            """
            INSERT INTO zonas_proteccion
            (orden_id, nombre, latitud, longitud)
            VALUES (?, ?, ?, ?)
            """,
            (orden_id, nombre.strip(), latitud, longitud)
        )

        conexion.commit()

        return jsonify({
            "mensaje": "Zona registrada correctamente",
            "id": cursor.lastrowid,
            "orden_id": orden_id,
            "nombre": nombre.strip(),
            "latitud": latitud,
            "longitud": longitud
        }), 201

    finally:
        conexion.close()


@zonas_bp.route("", methods=["GET"])
def consultar_zonas():

    conexion = obtener_conexion()

    try:
        zonas = conexion.execute(
            """
            SELECT
                zonas_proteccion.id,
                zonas_proteccion.nombre,
                zonas_proteccion.latitud,
                zonas_proteccion.longitud,
                zonas_proteccion.orden_id,
                ordenes.codigo AS codigo_orden
            FROM zonas_proteccion
            JOIN ordenes
                ON zonas_proteccion.orden_id = ordenes.id
            ORDER BY zonas_proteccion.id
            """
        ).fetchall()

        return jsonify([dict(zona) for zona in zonas]), 200

    finally:
        conexion.close()


@zonas_bp.route("/<int:zona_id>", methods=["GET"])
def consultar_zona(zona_id):

    conexion = obtener_conexion()

    try:
        zona = conexion.execute(
            """
            SELECT
                zonas_proteccion.id,
                zonas_proteccion.nombre,
                zonas_proteccion.latitud,
                zonas_proteccion.longitud,
                zonas_proteccion.orden_id,
                ordenes.codigo AS codigo_orden
            FROM zonas_proteccion
            JOIN ordenes
                ON zonas_proteccion.orden_id = ordenes.id
            WHERE zonas_proteccion.id = ?
            """,
            (zona_id,)
        ).fetchone()

        if zona is None:
            return jsonify({"error": "Zona no encontrada"}), 404

        return jsonify(dict(zona)), 200

    finally:
        conexion.close()

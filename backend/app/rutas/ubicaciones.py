
from flask import Blueprint, jsonify, request
from datetime import datetime

from ..database import obtener_conexion


ubicaciones_bp = Blueprint(
    "ubicaciones",
    __name__,
    url_prefix="/api/ubicaciones"
)


@ubicaciones_bp.route("", methods=["POST"])
def registrar_ubicacion():

    datos = request.get_json(silent=True)

    if not datos:
        return jsonify({"error": "Debe proporcionar los datos"}), 400

    persona_id = datos.get("persona_id")
    latitud = datos.get("latitud")
    longitud = datos.get("longitud")
    fecha_hora = datos.get("fecha_hora")

    if persona_id is None or isinstance(persona_id, bool):
        return jsonify({"error": "Debe proporcionar el ID de la persona"}), 400

    try:
        persona_id = int(persona_id)
    except (TypeError, ValueError):
        return jsonify({"error": "El ID de la persona debe ser un entero"}), 400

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

    if not isinstance(fecha_hora, str) or not fecha_hora.strip():
        return jsonify({"error": "Debe proporcionar fecha y hora"}), 400

    try:
        datetime.fromisoformat(fecha_hora)
    except ValueError:
        return jsonify({
            "error": "La fecha y hora deben tener formato ISO 8601"
        }), 400

    conexion = obtener_conexion()

    try:
        persona = conexion.execute(
            """
            SELECT id, identificacion, nombres, apellidos
            FROM personas_restringidas
            WHERE id = ?
            """,
            (persona_id,)
        ).fetchone()

        if persona is None:
            return jsonify({"error": "Persona restringida no encontrada"}), 404

        cursor = conexion.execute(
            """
            INSERT INTO ubicaciones
            (persona_id, latitud, longitud, fecha_hora)
            VALUES (?, ?, ?, ?)
            """,
            (persona_id, latitud, longitud, fecha_hora)
        )

        conexion.commit()

        return jsonify({
            "mensaje": "Ubicación registrada correctamente",
            "id": cursor.lastrowid,
            "persona_id": persona_id,
            "latitud": latitud,
            "longitud": longitud,
            "fecha_hora": fecha_hora
        }), 201

    finally:
        conexion.close()


@ubicaciones_bp.route("", methods=["GET"])
def consultar_ubicaciones():

    conexion = obtener_conexion()

    try:
        ubicaciones = conexion.execute(
            """
            SELECT
                ubicaciones.id,
                ubicaciones.persona_id,
                personas_restringidas.nombres,
                personas_restringidas.apellidos,
                ubicaciones.latitud,
                ubicaciones.longitud,
                ubicaciones.fecha_hora
            FROM ubicaciones
            JOIN personas_restringidas
                ON ubicaciones.persona_id = personas_restringidas.id
            ORDER BY ubicaciones.id
            """
        ).fetchall()

        return jsonify([dict(u) for u in ubicaciones]), 200

    finally:
        conexion.close()


@ubicaciones_bp.route("/<int:ubicacion_id>", methods=["GET"])
def consultar_ubicacion(ubicacion_id):

    conexion = obtener_conexion()

    try:
        ubicacion = conexion.execute(
            """
            SELECT
                ubicaciones.id,
                ubicaciones.persona_id,
                personas_restringidas.nombres,
                personas_restringidas.apellidos,
                ubicaciones.latitud,
                ubicaciones.longitud,
                ubicaciones.fecha_hora
            FROM ubicaciones
            JOIN personas_restringidas
                ON ubicaciones.persona_id = personas_restringidas.id
            WHERE ubicaciones.id = ?
            """,
            (ubicacion_id,)
        ).fetchone()

        if ubicacion is None:
            return jsonify({"error": "Ubicación no encontrada"}), 404

        return jsonify(dict(ubicacion)), 200

    finally:
        conexion.close()

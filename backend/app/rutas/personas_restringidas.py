
from flask import Blueprint, request, jsonify

from ..database import obtener_conexion

personas_restringidas_bp = Blueprint(
    "personas_restringidas",
    __name__,
    url_prefix="/api/personas-restringidas"
)


@personas_restringidas_bp.route("", methods=["POST"])
def registrar_persona():
    datos = request.get_json(silent=True)

    if not datos:
        return jsonify({"error": "Se requiere enviar información JSON"}), 400

    identificacion = datos.get("identificacion")
    nombres = datos.get("nombres")
    apellidos = datos.get("apellidos")

    if not all(
        isinstance(valor, str) and valor.strip()
        for valor in (identificacion, nombres, apellidos)
    ):
        return jsonify({
            "error": "Identificación, nombres y apellidos son obligatorios"
        }), 400

    conexion = obtener_conexion()

    try:
        cursor = conexion.execute(
            """
            INSERT INTO personas_restringidas
            (identificacion, nombres, apellidos)
            VALUES (?, ?, ?)
            """,
            (identificacion.strip(), nombres.strip(), apellidos.strip())
        )

        conexion.commit()

        return jsonify({
            "mensaje": "Persona restringida registrada correctamente",
            "id": cursor.lastrowid,
            "identificacion": identificacion.strip()
        }), 201

    except Exception as error:
        conexion.rollback()

        if "UNIQUE constraint failed" in str(error):
            return jsonify({
                "error": "Ya existe una persona con esa identificación"
            }), 409

        return jsonify({"error": "No fue posible registrar la persona"}), 500

    finally:
        conexion.close()


@personas_restringidas_bp.route("", methods=["GET"])
def consultar_personas():
    conexion = obtener_conexion()

    try:
        personas = conexion.execute(
            """
            SELECT id, identificacion, nombres, apellidos
            FROM personas_restringidas
            ORDER BY id
            """
        ).fetchall()

        return jsonify([dict(persona) for persona in personas]), 200

    finally:
        conexion.close()


@personas_restringidas_bp.route("/<int:persona_id>", methods=["GET"])
def consultar_persona(persona_id):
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

        return jsonify(dict(persona)), 200

    finally:
        conexion.close()

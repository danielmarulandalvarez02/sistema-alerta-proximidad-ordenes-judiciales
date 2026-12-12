
from flask import Blueprint, jsonify, request

from ..database import obtener_conexion


distancias_bp = Blueprint(
    "distancias",
    __name__,
    url_prefix="/api/zonas"
)


@distancias_bp.route("/<int:zona_id>/distancia", methods=["PUT"])
def configurar_distancia(zona_id):

    datos = request.get_json(silent=True)

    if not datos or "distancia_metros" not in datos:
        return jsonify({
            "error": "Debe proporcionar la distancia en metros"
        }), 400

    distancia = datos["distancia_metros"]

    if isinstance(distancia, bool):
        return jsonify({"error": "La distancia debe ser numérica"}), 400

    try:
        distancia = float(distancia)
    except (TypeError, ValueError):
        return jsonify({"error": "La distancia debe ser numérica"}), 400

    if distancia <= 0:
        return jsonify({
            "error": "La distancia debe ser mayor que cero"
        }), 400

    conexion = obtener_conexion()

    try:
        zona = conexion.execute(
            "SELECT id FROM zonas_proteccion WHERE id = ?",
            (zona_id,)
        ).fetchone()

        if zona is None:
            return jsonify({"error": "Zona no encontrada"}), 404

        configuracion = conexion.execute(
            "SELECT id FROM distancias_alerta WHERE zona_id = ?",
            (zona_id,)
        ).fetchone()

        if configuracion:
            conexion.execute(
                """
                UPDATE distancias_alerta
                SET distancia_metros = ?
                WHERE zona_id = ?
                """,
                (distancia, zona_id)
            )
        else:
            conexion.execute(
                """
                INSERT INTO distancias_alerta
                (zona_id, distancia_metros)
                VALUES (?, ?)
                """,
                (zona_id, distancia)
            )

        conexion.commit()

        return jsonify({
            "mensaje": "Distancia configurada correctamente",
            "zona_id": zona_id,
            "distancia_metros": distancia
        }), 200

    finally:
        conexion.close()


@distancias_bp.route("/<int:zona_id>/distancia", methods=["GET"])
def consultar_distancia(zona_id):

    conexion = obtener_conexion()

    try:
        configuracion = conexion.execute(
            """
            SELECT
                zonas_proteccion.id AS zona_id,
                zonas_proteccion.nombre,
                distancias_alerta.distancia_metros
            FROM zonas_proteccion
            LEFT JOIN distancias_alerta
                ON zonas_proteccion.id = distancias_alerta.zona_id
            WHERE zonas_proteccion.id = ?
            """,
            (zona_id,)
        ).fetchone()

        if configuracion is None:
            return jsonify({"error": "Zona no encontrada"}), 404

        if configuracion["distancia_metros"] is None:
            return jsonify({
                "error": "La zona todavía no tiene una distancia configurada"
            }), 404

        return jsonify(dict(configuracion)), 200

    finally:
        conexion.close()

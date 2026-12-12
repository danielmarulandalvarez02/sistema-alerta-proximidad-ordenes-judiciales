
from flask import Blueprint, jsonify

from ..database import obtener_conexion

ordenes_bp = Blueprint(
    "ordenes",
    __name__,
    url_prefix="/api/ordenes"
)


@ordenes_bp.route("", methods=["GET"])
def consultar_ordenes():
    conexion = obtener_conexion()

    try:
        ordenes = conexion.execute(
            """
            SELECT
                o.id,
                o.codigo,
                o.fecha_inicio,
                o.fecha_fin,
                o.estado,
                pp.nombres AS nombres_protegida,
                pp.apellidos AS apellidos_protegida,
                pr.nombres AS nombres_restringida,
                pr.apellidos AS apellidos_restringida
            FROM ordenes o
            INNER JOIN personas_protegidas pp
                ON o.persona_protegida_id = pp.id
            INNER JOIN personas_restringidas pr
                ON o.persona_restringida_id = pr.id
            ORDER BY o.id
            """
        ).fetchall()

        return jsonify([dict(orden) for orden in ordenes]), 200

    finally:
        conexion.close()


@ordenes_bp.route("/<int:orden_id>", methods=["GET"])
def consultar_orden(orden_id):
    conexion = obtener_conexion()

    try:
        orden = conexion.execute(
            """
            SELECT
                o.id,
                o.codigo,
                o.fecha_inicio,
                o.fecha_fin,
                o.estado,
                pp.nombres AS nombres_protegida,
                pp.apellidos AS apellidos_protegida,
                pr.nombres AS nombres_restringida,
                pr.apellidos AS apellidos_restringida
            FROM ordenes o
            INNER JOIN personas_protegidas pp
                ON o.persona_protegida_id = pp.id
            INNER JOIN personas_restringidas pr
                ON o.persona_restringida_id = pr.id
            WHERE o.id = ?
            """,
            (orden_id,)
        ).fetchone()

        if orden is None:
            return jsonify({"error": "Orden no encontrada"}), 404

        return jsonify(dict(orden)), 200

    finally:
        conexion.close()

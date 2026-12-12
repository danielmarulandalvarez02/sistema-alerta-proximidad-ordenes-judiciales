
from flask import Blueprint, jsonify, request

from ..database import obtener_conexion


estado_orden_bp = Blueprint(
    "estado_orden",
    __name__,
    url_prefix="/api/ordenes"
)

ESTADOS_PERMITIDOS = {
    "ACTIVA",
    "SUSPENDIDA",
    "VENCIDA",
    "FINALIZADA"
}


@estado_orden_bp.patch("/<int:orden_id>/estado")
def cambiar_estado(orden_id):

    datos = request.get_json(silent=True)

    if not datos or "estado" not in datos:
        return jsonify({
            "error": "Debe proporcionar el nuevo estado"
        }), 400

    nuevo_estado = datos["estado"]

    if not isinstance(nuevo_estado, str):
        return jsonify({
            "error": "El estado debe ser texto"
        }), 400

    nuevo_estado = nuevo_estado.strip().upper()

    if nuevo_estado not in ESTADOS_PERMITIDOS:
        return jsonify({
            "error": "Estado no permitido",
            "estados_permitidos": sorted(ESTADOS_PERMITIDOS)
        }), 400

    conexion = obtener_conexion()

    try:
        orden = conexion.execute(
            "SELECT id, estado FROM ordenes WHERE id = ?",
            (orden_id,)
        ).fetchone()

        if orden is None:
            return jsonify({
                "error": "Orden no encontrada"
            }), 404

        estado_anterior = orden["estado"]

        if estado_anterior == nuevo_estado:
            return jsonify({
                "mensaje": "La orden ya tiene ese estado",
                "id": orden_id,
                "estado": nuevo_estado
            }), 200

        conexion.execute(
            "UPDATE ordenes SET estado = ? WHERE id = ?",
            (nuevo_estado, orden_id)
        )

        conexion.execute(
            """
            INSERT INTO historial_ordenes (orden_id, descripcion)
            VALUES (?, ?)
            """,
            (
                orden_id,
                f"Estado cambiado de {estado_anterior} a {nuevo_estado}"
            )
        )

        conexion.commit()

        return jsonify({
            "mensaje": "Estado actualizado correctamente",
            "id": orden_id,
            "estado_anterior": estado_anterior,
            "estado_actual": nuevo_estado
        }), 200

    finally:
        conexion.close()

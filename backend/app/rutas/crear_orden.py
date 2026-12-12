
from datetime import date
from flask import Blueprint, request, jsonify

from ..database import obtener_conexion

crear_orden_bp = Blueprint(
    "crear_orden",
    __name__,
    url_prefix="/api/ordenes"
)


@crear_orden_bp.route("", methods=["POST"])
def registrar_orden():
    datos = request.get_json(silent=True)

    if not datos:
        return jsonify({"error": "Se requiere enviar información JSON"}), 400

    codigo = datos.get("codigo")
    protegida_id = datos.get("persona_protegida_id")
    restringida_id = datos.get("persona_restringida_id")
    fecha_inicio = datos.get("fecha_inicio")
    fecha_fin = datos.get("fecha_fin")

    if not isinstance(codigo, str) or not codigo.strip():
        return jsonify({"error": "El código de la orden es obligatorio"}), 400

    if type(protegida_id) is not int or type(restringida_id) is not int:
        return jsonify({"error": "Los identificadores de las personas deben ser números enteros"}), 400

    try:
        inicio = date.fromisoformat(fecha_inicio)
        fin = date.fromisoformat(fecha_fin)
    except (TypeError, ValueError):
        return jsonify({"error": "Las fechas deben tener formato AAAA-MM-DD"}), 400

    if fin < inicio:
        return jsonify({"error": "La fecha final no puede ser anterior a la inicial"}), 400

    conexion = obtener_conexion()

    try:
        protegida = conexion.execute(
            "SELECT id FROM personas_protegidas WHERE id = ?",
            (protegida_id,)
        ).fetchone()

        restringida = conexion.execute(
            "SELECT id FROM personas_restringidas WHERE id = ?",
            (restringida_id,)
        ).fetchone()

        if protegida is None or restringida is None:
            return jsonify({
                "error": "La persona protegida o restringida no existe"
            }), 404

        cursor = conexion.execute(
            """
            INSERT INTO ordenes (
                codigo,
                persona_protegida_id,
                persona_restringida_id,
                fecha_inicio,
                fecha_fin,
                estado
            )
            VALUES (?, ?, ?, ?, ?, 'ACTIVA')
            """,
            (
                codigo.strip(),
                protegida_id,
                restringida_id,
                fecha_inicio,
                fecha_fin
            )
        )

        conexion.commit()

        return jsonify({
            "mensaje": "Orden creada correctamente",
            "id": cursor.lastrowid,
            "codigo": codigo.strip(),
            "estado": "ACTIVA"
        }), 201

    except Exception as error:
        conexion.rollback()

        if "UNIQUE constraint failed" in str(error):
            return jsonify({"error": "El código de la orden ya existe"}), 409

        return jsonify({"error": "No fue posible crear la orden"}), 500

    finally:
        conexion.close()

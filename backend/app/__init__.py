from flask import Flask, jsonify
from flask_cors import CORS

from .database import inicializar_bd
from .rutas.personas_protegidas import personas_protegidas_bp
from .rutas.personas_restringidas import personas_restringidas_bp
from .rutas.ordenes import ordenes_bp
from .rutas.crear_orden import crear_orden_bp
from .rutas.actualizar_orden import actualizar_orden_bp
from .rutas.estado_orden import estado_orden_bp
from .rutas.zonas import zonas_bp
from .rutas.distancias import distancias_bp
from .rutas.ubicaciones import ubicaciones_bp


def crear_app():
    app = Flask(__name__)

    CORS(app, resources={r"/api/*": {"origins": "*"}})

    inicializar_bd()

    app.register_blueprint(personas_protegidas_bp)
    app.register_blueprint(personas_restringidas_bp)
    app.register_blueprint(ordenes_bp)
    app.register_blueprint(crear_orden_bp)
    app.register_blueprint(actualizar_orden_bp)
    app.register_blueprint(estado_orden_bp)
    app.register_blueprint(zonas_bp)
    app.register_blueprint(distancias_bp)
    app.register_blueprint(ubicaciones_bp)

    @app.route("/", methods=["GET"])
    def inicio():
        return jsonify({
            "mensaje": "API del Sistema de Alerta de Proximidad",
            "estado": "Funcionando"
        })

    @app.route("/api/estado", methods=["GET"])
    def estado():
        return jsonify({
            "api": "activa",
            "base_de_datos": "conectada"
        })

    return app

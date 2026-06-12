from flask import Flask, jsonify
from flask_cors import CORS
from .config.settings import settings
from .config.database import get_db
from .routes.product_routes import product_bp
from .routes.user_routes import user_bp
from .routes.order_routes import order_bp
from .routes.report_routes import report_bp
from .routes.health_routes import health_bp

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = settings.SECRET_KEY
    app.config["DEBUG"] = settings.DEBUG
    CORS(app)

    # Registro de Blueprints
    app.register_blueprint(product_bp, url_prefix="/produtos")
    app.register_blueprint(user_bp, url_prefix="/usuarios")
    app.register_blueprint(order_bp, url_prefix="/pedidos")
    app.register_blueprint(report_bp, url_prefix="/relatorios")
    app.register_blueprint(health_bp, url_prefix="/health")

    @app.route("/")
    def index():
        return jsonify({
            "mensagem": "Bem-vindo à API da Loja (MVC Refactored)",
            "versao": "1.1.0",
            "endpoints": {
                "produtos": "/produtos",
                "usuarios": "/usuarios",
                "pedidos": "/pedidos",
                "relatorios": "/relatorios/vendas",
                "health": "/health"
            }
        })

    # Error Handler centralizado
    @app.errorhandler(Exception)
    def handle_exception(e):
        return jsonify({"erro": str(e), "sucesso": False}), 500

    return app

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        get_db()
    app.run(host="0.0.0.0", port=settings.PORT, debug=settings.DEBUG)

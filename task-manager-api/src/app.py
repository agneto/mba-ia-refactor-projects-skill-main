from flask import Flask, jsonify
from flask_cors import CORS
from .config.database import db
from .config.settings import Config
from .routes.task_routes import task_bp
from .routes.user_routes import user_bp
import datetime

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    CORS(app)
    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(task_bp)
    app.register_blueprint(user_bp)
    
    # Optional: Register report blueprint if it exists
    try:
        from .routes.report_routes import report_bp
        app.register_blueprint(report_bp)
    except ImportError:
        pass

    @app.route('/health')
    def health():
        return {'status': 'ok', 'timestamp': str(datetime.datetime.now())}

    @app.route('/')
    def index():
        return {'message': 'Task Manager API (MVC Refactored)', 'version': '1.1.0'}

    @app.errorhandler(Exception)
    def handle_exception(e):
        # Basic error logging could be added here
        return jsonify({"error": str(e), "success": False}), 500

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=app.config['DEBUG'], host=app.config['HOST'], port=app.config['PORT'])

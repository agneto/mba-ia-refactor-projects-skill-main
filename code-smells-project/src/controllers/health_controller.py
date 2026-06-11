from flask import jsonify
from ..config.database import get_db
from ..models import product as product_model
from ..models import user as user_model
from ..models import order as order_model

def health_check():
    try:
        db = get_db()
        db.execute("SELECT 1")
        
        # Simplified counts for health check
        return jsonify({
            "status": "ok",
            "database": "connected",
            "versao": "1.0.0",
            "ambiente": "producao"
        }), 200
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500

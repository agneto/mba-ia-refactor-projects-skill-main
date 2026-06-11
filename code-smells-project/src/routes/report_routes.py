from flask import Blueprint
from ..controllers import report_controller

report_bp = Blueprint('reports', __name__)

report_bp.route("/vendas", methods=["GET"])(report_controller.relatorio_vendas)

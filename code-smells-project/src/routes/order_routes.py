from flask import Blueprint
from ..controllers import order_controller

order_bp = Blueprint('orders', __name__)

order_bp.route("/", methods=["POST"])(order_controller.criar_pedido)
order_bp.route("/", methods=["GET"])(order_controller.listar_todos_pedidos)
order_bp.route("/usuario/<int:usuario_id>", methods=["GET"])(order_controller.listar_pedidos_usuario)
order_bp.route("/<int:pedido_id>/status", methods=["PUT"])(order_controller.atualizar_status_pedido)

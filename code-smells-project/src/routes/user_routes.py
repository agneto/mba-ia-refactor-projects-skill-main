from flask import Blueprint
from ..controllers import user_controller

user_bp = Blueprint('users', __name__)

user_bp.route("/", methods=["GET"])(user_controller.listar_usuarios)
user_bp.route("/<int:id>", methods=["GET"])(user_controller.buscar_usuario)
user_bp.route("/", methods=["POST"])(user_controller.criar_usuario)
user_bp.route("/login", methods=["POST"])(user_controller.login)

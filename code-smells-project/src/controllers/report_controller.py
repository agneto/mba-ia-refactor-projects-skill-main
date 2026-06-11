from flask import jsonify
from ..models import report as report_model

def relatorio_vendas():
    try:
        relatorio = report_model.get_relatorio_vendas()
        return jsonify({"dados": relatorio, "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

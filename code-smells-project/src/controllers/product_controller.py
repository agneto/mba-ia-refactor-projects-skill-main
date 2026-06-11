from flask import request, jsonify
from ..models import product as product_model

def listar_produtos():
    try:
        produtos = product_model.get_todos_produtos()
        return jsonify({"dados": produtos, "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def buscar_produto(id):
    try:
        produto = product_model.get_produto_por_id(id)
        if produto:
            return jsonify({"dados": produto, "sucesso": True}), 200
        else:
            return jsonify({"erro": "Produto não encontrado", "sucesso": False}), 404
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def criar_produto():
    try:
        dados = request.get_json()
        if not dados:
            return jsonify({"erro": "Dados inválidos"}), 400
        
        # Validações básicas
        campos_obrigatorios = ["nome", "preco", "estoque"]
        for campo in campos_obrigatorios:
            if campo not in dados:
                return jsonify({"erro": f"Campo {campo} é obrigatório"}), 400

        nome = dados["nome"]
        descricao = dados.get("descricao", "")
        preco = dados["preco"]
        estoque = dados["estoque"]
        categoria = dados.get("categoria", "geral")

        if preco < 0 or estoque < 0:
            return jsonify({"erro": "Preço e estoque não podem ser negativos"}), 400

        id = product_model.criar_produto(nome, descricao, preco, estoque, categoria)
        return jsonify({"dados": {"id": id}, "sucesso": True, "mensagem": "Produto criado"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def atualizar_produto(id):
    try:
        dados = request.get_json()
        if not product_model.get_produto_por_id(id):
            return jsonify({"erro": "Produto não encontrado"}), 404

        nome = dados.get("nome")
        descricao = dados.get("descricao", "")
        preco = dados.get("preco")
        estoque = dados.get("estoque")
        categoria = dados.get("categoria", "geral")

        product_model.atualizar_produto(id, nome, descricao, preco, estoque, categoria)
        return jsonify({"sucesso": True, "mensagem": "Produto atualizado"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def deletar_produto(id):
    try:
        if not product_model.get_produto_por_id(id):
            return jsonify({"erro": "Produto não encontrado"}), 404
        product_model.deletar_produto(id)
        return jsonify({"sucesso": True, "mensagem": "Produto deletado"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def buscar_produtos():
    try:
        termo = request.args.get("q", "")
        categoria = request.args.get("categoria")
        preco_min = request.args.get("preco_min")
        preco_max = request.args.get("preco_max")

        if preco_min: preco_min = float(preco_min)
        if preco_max: preco_max = float(preco_max)

        resultados = product_model.buscar_produtos(termo, categoria, preco_min, preco_max)
        return jsonify({"dados": resultados, "total": len(resultados), "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

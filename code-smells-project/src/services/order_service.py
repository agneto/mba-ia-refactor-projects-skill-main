from ..models import product as product_model
from ..models import order as order_model

def realizar_pedido(usuario_id, itens):
    total = 0
    itens_processados = []

    for item in itens:
        produto = product_model.get_produto_por_id(item["produto_id"])
        if produto is None:
            return {"erro": f"Produto {item['produto_id']} não encontrado"}
        
        if produto["estoque"] < item["quantidade"]:
            return {"erro": f"Estoque insuficiente para {produto['nome']}"}
        
        preco_unitario = produto["preco"]
        total += preco_unitario * item["quantidade"]
        
        itens_processados.append({
            "produto_id": item["produto_id"],
            "quantidade": item["quantidade"],
            "preco_unitario": preco_unitario
        })

    pedido_id = order_model.criar_pedido(usuario_id, total, itens_processados)
    
    # Simulação de notificações (em um cenário real, seriam chamadas assíncronas)
    print(f"NOTIFICAÇÃO: Pedido {pedido_id} criado para usuário {usuario_id}")
    
    return {"pedido_id": pedido_id, "total": total}

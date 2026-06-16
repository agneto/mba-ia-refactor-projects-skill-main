================================
ARCHITECTURE AUDIT REPORT
================================
Project: code-smells-project
Stack:   Python + Flask
Files:   4 analisados | ~450 linhas de código

## Summary
CRITICAL: 1 | HIGH: 0 | MEDIUM: 2 | LOW: 2

## Findings

### [CRITICAL] SQL Injection
File: models.py:17, 34, 50, 78, 110, 142, 172, 227, 230, 237, 252, 255, 260
Description: Queries SQL construídas via concatenação de strings em múltiplos métodos de busca, inserção e atualização.
Impact: Risco total de comprometimento do banco de dados e vazamento de dados sensíveis.
Recommendation: Utilizar parametrização de queries (placeholders ?) fornecida pelo driver sqlite3.

### [MEDIUM] Query N+1
File: models.py:180, 201
Description: Busca de itens de pedido dentro de um loop que itera sobre os pedidos (em get_pedidos_usuario e get_todos_pedidos).
Impact: Degradação de performance proporcional ao número de pedidos.
Recommendation: Utilizar JOIN ou buscar todos os itens necessários em uma única query posterior.

### [MEDIUM] Inconsistent Error Handling
File: controllers.py:25, 45, 80
Description: Uso de blocos try/except genéricos que retornam mensagens de erro vagas como "erro interno" sem logging adequado.
Impact: Dificulta severamente o rastreamento de falhas em produção e o debug da aplicação.
Recommendation: Implementar uma estratégia de logging centralizada e retornar mensagens de erro mais informativas (ou códigos de erro padrão).

### [LOW] Magic Numbers
File: models.py:218
Description: Regras de negócio para descontos (10000, 5000, 0.1) definidas diretamente nos cálculos sem explicação.
Impact: Torna o código difícil de entender e propenso a erros durante alterações de regras comerciais.
Recommendation: Extrair valores para constantes nomeadas em um arquivo de configuração.

### [LOW] Inconsistent Naming Conventions
File: models.py:5, 12, 150
Description: Mistura de nomenclatura em português (get_todos_produtos) e inglês (result, rows) no mesmo contexto.
Impact: Prejudica a padronização e a legibilidade do código para outros desenvolvedores.
Recommendation: Adotar um único idioma e padrão de nomenclatura (ex: snake_case em inglês) para todo o projeto.

================================
Total: 5 findings
================================

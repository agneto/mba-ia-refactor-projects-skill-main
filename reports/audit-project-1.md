================================
ARCHITECTURE AUDIT REPORT
================================
Project: code-smells-project
Stack:   Python + Flask
Files:   4 analisados | ~450 linhas de código

## Summary
CRITICAL: 3 | HIGH: 1 | MEDIUM: 2 | LOW: 1

## Findings

### [CRITICAL] SQL Injection
File: models.py:17, 34, 50, 78, 110, 142, 172, 227, 230, 237, 252, 255, 260
Description: Queries SQL construídas via concatenação de strings em múltiplos métodos de busca, inserção e atualização.
Impact: Risco total de comprometimento do banco de dados e vazamento de dados sensíveis.
Recommendation: Utilizar parametrização de queries (placeholders ?) fornecida pelo driver sqlite3.

### [CRITICAL] Hardcoded Credentials
File: app.py:7
Description: SECRET_KEY definida diretamente no código fonte: "minha-chave-super-secreta-123".
Impact: Facilita sequestro de sessões e compromete a integridade da criptografia da aplicação se o código for exposto.
Recommendation: Mover segredos para variáveis de ambiente (.env) ou arquivo de configuração externo.

### [CRITICAL] Admin Remote Code Execution / SQLi
File: app.py:53
Description: Endpoint "/admin/query" aceita SQL arbitrário do cliente e o executa diretamente.
Impact: Permite que qualquer atacante execute comandos administrativos ou destrua o banco de dados.
Recommendation: Remover este endpoint ou restringir a comandos pré-definidos e autenticados.

### [HIGH] Business Logic in Models / God File
File: models.py
Description: O arquivo concentra persistência, lógica de negócio (cálculo de descontos), e notificações (prints simulando emails/SMS).
Impact: Alta dificuldade de manutenção e testes unitários. Violação clara do princípio de responsabilidade única.
Recommendation: Separar em camadas Model (dados), Service (negócio) e Controller (fluxo).

### [MEDIUM] Query N+1
File: models.py:180, 201
Description: Busca de itens de pedido dentro de um loop que itera sobre os pedidos (em get_pedidos_usuario e get_todos_pedidos).
Impact: Degradação de performance proporcional ao número de pedidos.
Recommendation: Utilizar JOIN ou buscar todos os itens necessários em uma única query posterior.

### [MEDIUM] Hardcoded Configs in Health Check
File: controllers.py:270
Description: Endpoint de health check expõe a secret_key e caminho do banco de dados.
Impact: Vazamento de informações de infraestrutura para usuários não autenticados.
Recommendation: Remover informações sensíveis do retorno do health check.

### [LOW] Magic Numbers
File: models.py:218
Description: Regras de desconto baseadas em valores fixos (10000, 5000, 1000) sem constantes nomeadas.
Impact: Dificulta a alteração das regras comerciais no futuro.
Recommendation: Extrair valores para constantes ou arquivo de configuração.

================================
Total: 7 findings
================================

================================
ARCHITECTURE AUDIT REPORT
================================
Project: task-manager-api
Stack:   Python + Flask
Files:   ~10 analisados | ~600 linhas de código

## Summary
CRITICAL: 0 | HIGH: 1 | MEDIUM: 2 | LOW: 2

## Findings

### [HIGH] Business Logic in Routes (MVC Violation)
File: routes/task_routes.py:17-48
Description: Lógica de cálculo de tarefas atrasadas (overdue) implementada diretamente no Blueprint da rota.
Impact: Violação do padrão MVC, dificultando o reuso da lógica e a realização de testes unitários isolados.
Recommendation: Mover a lógica de cálculo de 'overdue' para uma propriedade no modelo ou para um Service.

### [MEDIUM] Incomplete Error Handling
File: routes/task_routes.py:64
Description: Captura de exceções genéricas que retornam 'Erro interno' sem registrar logs detalhados do erro real.
Impact: Torna o diagnóstico de falhas em produção extremamente difícil para a equipe técnica.
Recommendation: Implementar logging adequado e retornar mensagens de erro padronizadas.

### [MEDIUM] Redundant Serialization
File: routes/task_routes.py:19-29
Description: Lógica de conversão de modelos SQLAlchemy para dicionários duplicada manualmente em múltiplas funções de rota.
Impact: Aumento da dívida técnica e dificuldade em manter a consistência do formato da API.
Recommendation: Implementar um método 'to_dict' centralizado nos modelos ou usar Marshmallow.

### [LOW] String Manipulation for Lists
File: models/task.py:25
Description: Campo 'tags' é armazenado e manipulado como uma string separada por vírgula em vez de uma estrutura de dados dedicada.
Impact: Propenso a erros de parsing e dificulta buscas complexas por tags no banco de dados.
Recommendation: Utilizar uma tabela de relacionamento N:N para gerenciar tags de forma estruturada.

### [LOW] Hardcoded Default Values
File: routes/task_routes.py:110, 150
Description: Valores padrão de prioridade (3) e status ('pending') definidos diretamente nas rotas em vez de constantes.
Impact: Espalha regras de configuração pelo código, dificultando mudanças globais de comportamento.
Recommendation: Centralizar valores padrão em um arquivo de configurações ou constantes nos modelos.

================================
Total: 5 findings
================================

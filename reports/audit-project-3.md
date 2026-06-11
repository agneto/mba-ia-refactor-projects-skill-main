================================
ARCHITECTURE AUDIT REPORT
================================
Project: task-manager-api
Stack:   Python + Flask
Files:   ~10 analisados | ~600 linhas de código

## Summary
CRITICAL: 1 | HIGH: 2 | MEDIUM: 1 | LOW: 1

## Findings

### [CRITICAL] Hardcoded Credentials
File: app.py:14, services/notification_service.py:10,11
Description: SECRET_KEY e credenciais de SMTP (email e senha) estão expostas diretamente no código fonte.
Impact: Permite que qualquer pessoa com acesso ao código comprometa as sessões dos usuários e utilize o serviço de e-mail de forma indevida.
Recommendation: Mover segredos para variáveis de ambiente (.env) e carregar via arquivo de configuração.

### [HIGH] Business Logic in Routes (MVC Violation)
File: routes/task_routes.py:17-48
Description: A lógica de cálculo de tarefas atrasadas (overdue) e a busca manual de nomes de usuários e categorias estão implementadas diretamente na função da rota.
Impact: Dificulta o reaproveitamento dessa lógica em outras partes do sistema e torna o código da rota excessivamente complexo e difícil de testar.
Recommendation: Mover a lógica de cálculo de 'overdue' para o modelo 'Task' ou para um Service, e utilizar relacionamentos do SQLAlchemy para buscar dados relacionados.

### [HIGH] Poor Data Validation and Type Safety
File: routes/task_routes.py:133,184
Description: O código tenta converter inputs para int ou data sem garantias suficientes, e o tratamento de tags como string separada por vírgula é frágil.
Impact: Risco de exceções em tempo de execução e dados inconsistentes no banco de dados.
Recommendation: Utilizar esquemas de validação (como Marshmallow ou Pydantic) e tratar relacionamentos de tags de forma mais estruturada.

### [MEDIUM] Incomplete Error Handling
File: routes/task_routes.py:64
Description: Blocos try-except genéricos que retornam 'Erro interno' sem registrar a causa real do erro.
Impact: Torna o debug e a manutenção extremamente difíceis, pois os desenvolvedores não sabem o que falhou.
Recommendation: Implementar logs detalhados e retornar mensagens de erro mais informativas (em ambiente de dev) ou códigos de erro específicos.

### [LOW] Redundant Logic and Mapping
File: routes/task_routes.py:19-29, models/task.py:27-38
Description: A conversão de objetos do modelo para dicionários está duplicada e implementada manualmente de forma verbosa.
Impact: Aumento da manutenção; qualquer campo novo precisa ser adicionado em múltiplos lugares.
Recommendation: Utilizar uma classe base ou biblioteca de serialização para automatizar o 'to_dict'.

================================
Total: 5 findings
================================

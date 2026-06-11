================================
ARCHITECTURE AUDIT REPORT
================================
Project: ecommerce-api-legacy
Stack:   Node.js + Express
Files:   3 analisados | ~350 linhas de código

## Summary
CRITICAL: 2 | HIGH: 3 | MEDIUM: 1 | LOW: 1

## Findings

### [CRITICAL] Hardcoded Credentials
File: src/utils.js:1
Description: Configurações sensíveis como senhas de banco de dados e chaves de gateway de pagamento ('pk_live_1234567890abcdef') estão expostas no código.
Impact: Exposição de segredos críticos, facilitando acessos não autorizados e comprometendo a segurança financeira.
Recommendation: Mover todas as configurações para variáveis de ambiente (.env).

### [CRITICAL] Weak Cryptography (Bad Crypto)
File: src/utils.js:18
Description: Função 'badCrypto' utiliza um loop de codificação Base64 extremamente ineficiente e inseguro para gerar hashes de senhas.
Impact: Senhas de usuários podem ser facilmente quebradas ou revertidas, pois o algoritmo não possui salting nem resistência a ataques de força bruta.
Recommendation: Utilizar bibliotecas padrão como 'bcrypt' ou 'argon2' para hashing de senhas.

### [HIGH] God Class / God Method
File: src/AppManager.js
Description: A classe 'AppManager' centraliza a inicialização do DB, configuração de rotas e toda a lógica de negócio (checkout, relatórios, deleção).
Impact: Código difícil de testar, manter e escalar. Violação do Single Responsibility Principle (SRP).
Recommendation: Separar em camadas MVC: Models para DB, Controllers para lógica de fluxo e Routes para endpoints.

### [HIGH] Data Integrity Violation (Orphaned Records)
File: src/AppManager.js:140
Description: A deleção de usuários remove o registro da tabela 'users' mas mantém registros órfãos em 'enrollments' e 'payments'.
Impact: Inconsistência no banco de dados e erros em relatórios futuros que tentarem acessar dados de usuários deletados.
Recommendation: Implementar deleção em cascata ou (preferencialmente) Soft Delete.

### [HIGH] Global State Mutability
File: src/utils.js:10
Description: Uso de variáveis globais 'globalCache' e 'totalRevenue' para gerenciar estado e cache da aplicação.
Impact: Dificulta o rastreamento de mudanças de estado e impede a execução de múltiplas instâncias da API (escalabilidade horizontal).
Recommendation: Utilizar uma solução de cache como Redis ou banco de dados para estado compartilhado.

### [MEDIUM] Query N+1 / Performance Bottleneck
File: src/AppManager.js:93
Description: O relatório financeiro realiza múltiplas queries aninhadas (enrollments -> users -> payments) dentro de loops.
Impact: Degradação de performance severa conforme o número de cursos e alunos aumenta.
Recommendation: Utilizar JOINs SQL para buscar todos os dados necessários em uma única operação.

### [LOW] Poor Variable Naming
File: src/AppManager.js:37
Description: Uso de nomes de variáveis pouco descritivos como 'u', 'e', 'p', 'cid', 'cc'.
Impact: Prejudica a legibilidade e manutenibilidade do código.
Recommendation: Utilizar nomes semânticos (ex: 'username', 'email', 'courseId').

================================
Total: 7 findings
================================

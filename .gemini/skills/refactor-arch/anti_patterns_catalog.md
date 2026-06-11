# Catálogo de Anti-patterns

Este catálogo lista os anti-patterns a serem detectados, com seus sinais de detecção e classificação de severidade.

## 1. SQL Injection (CRITICAL)
- **Sinal:** Concatenação de strings em queries SQL (ex: `"SELECT ... WHERE id = " + id`).
- **Impacto:** Permite execução de comandos arbitrários no banco de dados.

## 2. Hardcoded Credentials (CRITICAL)
- **Sinal:** Chaves de API, segredos, senhas ou tokens definidos diretamente como strings literais no código.
- **Impacto:** Exposição de segredos críticos em controle de versão.

## 3. God Class / God File (CRITICAL)
- **Sinal:** Um único arquivo ou classe que gerencia múltiplos domínios, acesso a dados, lógica de negócio e roteamento.
- **Impacto:** Impossível de testar e manter; alta fragilidade.

## 4. Weak Cryptography / Bad Crypto (HIGH)
- **Sinal:** Uso de algoritmos de hash caseiros, MD5, SHA1 para senhas, ou falta de salt.
- **Impacto:** Senhas de usuários podem ser facilmente quebradas.

## 5. Logic in Controller/Route (HIGH)
- **Sinal:** Controllers ou rotas contendo lógica de negócio complexa, queries SQL diretas ou validações extensas.
- **Impacto:** Dificulta a reutilização de lógica e testes unitários.

## 6. Query N+1 (MEDIUM)
- **Sinal:** Execução de uma query dentro de um loop que itera sobre resultados de uma query anterior.
- **Impacto:** Degradação de performance em larga escala.

## 7. Global State Mutability (MEDIUM)
- **Sinal:** Uso extensivo de variáveis globais para armazenar estado da aplicação ou cache.
- **Impacto:** Comportamento imprevisível e dificuldade em escalar.

## 8. Magic Numbers / Strings (LOW)
- **Sinal:** Valores fixos usados em cálculos ou lógica sem explicação (ex: `if total > 1000: discount = 0.1`).
- **Impacto:** Código difícil de entender e manter.

## 9. Deprecated APIs (MEDIUM)
- **Sinal:**
  - Python: Uso de `flask.escape` (usar `markupsafe.escape`).
  - Node.js: Uso de `new Buffer()` (usar `Buffer.from()`).
- **Impacto:** Risco de quebra em futuras atualizações e vulnerabilidades conhecidas.

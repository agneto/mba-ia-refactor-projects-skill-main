# Playbook de Refatoração

Estratégias de transformação para eliminar anti-patterns.

## 1. Eliminar SQL Injection
- **Antes:** `cursor.execute("SELECT * FROM users WHERE id = " + user_id)`
- **Depois:** `cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))`
- **Ação:** Substituir concatenação por parâmetros/placeholders do driver.

## 2. Extrair Configurações Hardcoded
- **Antes:** `app.config['SECRET_KEY'] = 'minha-chave-123'`
- **Depois:** `app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-key')`
- **Ação:** Mover segredos para `src/config/settings.py` e usar variáveis de ambiente.

## 3. Decompor God Files
- **Ação:** Identificar domínios (ex: Produto, Usuário) e mover lógica para arquivos específicos em `models/` e `controllers/`.

## 4. Fortalecer Criptografia
- **Ação:** Substituir algoritmos caseiros por bibliotecas padrão como `bcrypt` ou `argon2`. No Node, usar `crypto.scryptSync`.

## 5. Mover Lógica de Rotas para Controllers
- **Ação:** Em arquivos de rota, extrair o corpo da função anônima para uma função nomeada em um arquivo no diretório `controllers/`.

## 6. Resolver Query N+1
- **Antes:** Buscar itens um por um em um loop.
- **Depois:** Usar `JOIN` ou `IN (...)` para buscar todos os itens relacionados em uma única query.

## 7. Eliminar Estado Global
- **Ação:** Injetar instâncias de cache ou banco de dados via construtores ou parâmetros, em vez de acessar variáveis globais.

## 8. Tratar Erros Centralizadamente
- **Ação:** Criar um middleware de erro que captura exceções e retorna um JSON padronizado, eliminando blocos `try/except` repetitivos.

## 9. Atualizar APIs Deprecated
- **Python:** `escape()` de `markupsafe` em vez de `flask`.
- **Node.js:** `Buffer.from()` em vez de `new Buffer()`.

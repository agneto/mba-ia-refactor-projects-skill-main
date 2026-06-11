# Playbook de Refatoração

Este guia contém padrões concretos de transformação para as refatorações MVC.

## 1. Eliminar SQL Injection (Python)
- **Antes:** `cursor.execute("SELECT * FROM users WHERE id = " + user_id)`
- **Depois:** `cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))`
- **Ação:** Substituir concatenação por parâmetros/placeholders.

## 2. Eliminar SQL Injection (Node.js)
- **Antes:** `db.all("SELECT * FROM courses WHERE title = '" + title + "'", ...)`
- **Depois:** `db.all("SELECT * FROM courses WHERE title = ?", [title], ...)`
- **Ação:** Usar placeholders do driver sqlite3.

## 3. Extrair Configurações Hardcoded (Python)
- **Antes:** `app.config['SECRET_KEY'] = '12345'`
- **Depois:** `app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-key')`
- **Ação:** Mover para `src/config/settings.py` e usar variáveis de ambiente.

## 4. Extrair Configurações Hardcoded (Node.js)
- **Antes:** `const key = "pk_live_12345";`
- **Depois:** `const key = process.env.PAYMENT_KEY || "pk_test_123";`
- **Ação:** Centralizar em `src/config/index.js`.

## 5. Fortalecer Criptografia (Node.js)
- **Antes:** `let hash = Buffer.from(pwd).toString('base64');`
- **Depois:** 
  ```javascript
  const crypto = require('crypto');
  const salt = crypto.randomBytes(16).toString('hex');
  const hash = crypto.scryptSync(pwd, salt, 64).toString('hex');
  ```
- **Ação:** Usar `crypto.scryptSync` com salt único por usuário.

## 6. Resolver Query N+1 (SQL)
- **Antes:** 
  ```sql
  -- Loop em código buscando itens para cada pedido
  SELECT * FROM pedidos;
  SELECT * FROM itens WHERE pedido_id = 1; -- N vezes
  ```
- **Depois:** 
  ```sql
  SELECT p.*, i.* FROM pedidos p LEFT JOIN itens i ON p.id = i.pedido_id;
  ```
- **Ação:** Utilizar `LEFT JOIN` ou `Eager Loading` para reduzir chamadas ao DB.

## 7. Mover Lógica de Rotas para Controllers (Flask)
- **Antes:** 
  ```python
  @app.route("/health")
  def health():
      # Lógica de DB aqui...
      return jsonify({"status": "ok"})
  ```
- **Depois:** 
  ```python
  # routes/health_routes.py
  health_bp.route("/health")(health_controller.check)
  # controllers/health_controller.py
  def check(): return jsonify({"status": "ok"})
  ```
- **Ação:** Extrair funções anônimas/decoradas para métodos nomeados em Controllers.

## 8. Tratamento de Erros Centralizado (Express)
- **Antes:** `try { ... } catch (e) { res.status(500).send("Erro"); }` em cada rota.
- **Depois:** 
  ```javascript
  app.use((err, req, res, next) => {
      res.status(500).json({ error: err.message });
  });
  ```
- **Ação:** Remover try/catch repetitivos e usar middleware de erro.

## 9. Composição via Factory (Flask)
- **Antes:** `app = Flask(__name__)` com tudo registrado no mesmo arquivo.
- **Depois:** 
  ```python
  def create_app():
      app = Flask(__name__)
      app.register_blueprint(bp)
      return app
  ```
- **Ação:** Implementar o padrão Application Factory para melhor testabilidade.

# E-commerce API (MVC Refactored)

API de E-commerce em Python/Flask, refatorada para o padrão MVC como parte do desafio `refactor-arch`.

## Como Rodar

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar ambiente (opcional)
O projeto utiliza variáveis de ambiente. Veja `.env.example`.

### 3. Iniciar a aplicação
```bash
python3 -m src.app
```

A aplicação sobe em `http://localhost:5000`. O banco SQLite (`loja.db`) é criado automaticamente no primeiro boot via `Composition Root`.

## Estrutura Refatorada
- `src/models/`: Persistência e dados.
- `src/controllers/`: Lógica de orquestração.
- `src/routes/`: Definição de endpoints via Blueprints.
- `src/config/`: Configurações centralizadas.

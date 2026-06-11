# Task Manager API (MVC Refactored)

Esta API foi refatorada para o padrão MVC rigoroso como parte do desafio `refactor-arch`. A lógica de negócio, acesso a dados e roteamento foram separados em camadas distintas dentro do diretório `src/`.

## Estrutura do Projeto

```
task-manager-api/
├── src/
│   ├── app.py              # Composition Root (Flask Factory)
│   ├── config/             # Configurações (DB, Settings via ENV)
│   ├── controllers/        # Lógica de controle e orquestração
│   ├── models/             # Modelos de dados (SQLAlchemy)
│   ├── routes/             # Definição de endpoints (Blueprints)
│   ├── services/           # Serviços externos (Email/Notificação)
│   └── utils/              # Helpers e utilitários
├── seed.py                 # Script para popular o banco de dados
├── requirements.txt        # Dependências do projeto
└── .gemini/skills/         # Skill de refatoração utilizada
```

## Como Executar

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar ambiente (opcional)
O projeto utiliza variáveis de ambiente para configurações sensíveis. Caso não definidas, valores padrão serão usados.
- `DATABASE_URL`: URL de conexão do banco (padrão: `sqlite:///tasks.db`)
- `SECRET_KEY`: Chave para sessões (padrão: `super-secret-key-123`)

### 3. Popular o banco de dados
```bash
python3 -m src.seed
```

### 4. Iniciar a aplicação
```bash
python -m src.app
```

A API estará disponível em `http://localhost:5000`.

## Endpoints Principais
- `GET /tasks`: Lista todas as tarefas
- `GET /users`: Lista todos os usuários
- `GET /categories`: Lista todas as categorias
- `GET /reports/summary`: Relatório consolidado do sistema
- `GET /health`: Status da aplicação

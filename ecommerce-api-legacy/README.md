# E-commerce LMS API (MVC Refactored)

LMS API com fluxo de checkout em Node.js/Express, refatorada para o padrão MVC como parte do desafio `refactor-arch`.

## Como Rodar

### 1. Instalar dependências
```bash
npm install
```

### 2. Configurar ambiente (opcional)
Copie `.env.example` para `.env` e ajuste as variáveis.

### 3. Iniciar a aplicação
```bash
npm start
```

A aplicação sobe em `http://localhost:3000`. O banco SQLite é em memória e carrega seeds automaticamente no boot.

Exemplos de requisições estão em `api.http`.

## Estrutura Refatorada
- `src/models/`: Acesso a dados e entidades de domínio.
- `src/controllers/`: Orquestração de fluxos (checkout, usuários, relatórios).
- `src/routes/`: Definição de endpoints Express.
- `src/config/`: Configurações centralizadas via variáveis de ambiente.
- `src/utils/`: Utilitários de segurança (hash de senhas).

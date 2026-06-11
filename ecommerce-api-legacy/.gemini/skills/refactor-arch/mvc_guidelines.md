# Guidelines de Arquitetura MVC

Regras para a estrutura alvo Model-View-Controller.

## Estrutura de Diretórios Alvo

```
src/
├── config/         # Configurações, variáveis de ambiente, settings
├── models/         # Definição de dados e lógica de acesso (DB)
├── controllers/    # Lógica de controle de fluxo e orquestração
├── routes/         # Definição de rotas/endpoints (Views no contexto API)
├── services/       # Lógica de negócio complexa (opcional, mas recomendado)
├── middlewares/    # Tratamento de erros, autenticação, logs
└── app.py (ou server.js) # Ponto de entrada / Composition Root
```

## Responsabilidades

- **Models:**
  - Definem a estrutura dos dados.
  - Única camada que interage com o Banco de Dados.
  - Implementam validações de integridade de dados.
- **Controllers:**
  - Recebem dados das rotas/views.
  - Orquestram chamadas para Models ou Services.
  - Retornam a resposta formatada.
  - **NÃO** devem conter lógica de acesso a dados (SQL).
- **Routes (Views):**
  - Definem os caminhos da API.
  - Mapeiam métodos HTTP para funções nos Controllers.
  - Fazem validações básicas de input (ex: presença de campos).
- **Config:**
  - Carregam variáveis de ambiente.
  - Centralizam strings de conexão e chaves de segurança.

# Criação de Skills — Refatoração Arquitetural Automatizada

Este repositório contém a entrega do desafio de criação de uma Skill para o Gemini CLI, focada em análise, auditoria e refatoração de projetos legados para o padrão MVC.

## Objetivo

Entrega de uma Skill (`refactor-arch`) capaz de:
- Analisar codebases detectando stack tecnológica e arquitetura.
- Identificar anti-patterns e code smells com severidade e localização exata.
- Gerar relatórios de auditoria estruturados.
- Refatorar projetos para o padrão MVC, garantindo a separação de responsabilidades.
- Validar o funcionamento pós-refatoração.

---

## 1. Análise Manual

### Projeto 1: code-smells-project (Python/Flask)
1. **[CRITICAL] SQL Injection**: Queries construídas via concatenação em `models.py`.
2. **[CRITICAL] Hardcoded Credentials**: `SECRET_KEY` exposta em `app.py`.
3. **[HIGH] God Class**: `models.py` contém persistência, lógica de negócio e notificações.
4. **[MEDIUM] Query N+1**: Busca de itens dentro de loops em relatórios.
5. **[LOW] Magic Numbers**: Valores de desconto fixos sem constantes nomeadas.

### Projeto 2: ecommerce-api-legacy (Node.js/Express)
1. **[CRITICAL] Hardcoded Credentials**: Senhas de DB e chaves de API expostas em `utils.js`.
2. **[CRITICAL] Weak Cryptography**: Função `badCrypto` usando hash inseguro sem salt.
3. **[HIGH] God Class**: `AppManager.js` centraliza rotas, DB e lógica.
4. **[MEDIUM] Query N+1**: Relatórios financeiros com queries aninhadas.
5. **[LOW] Poor Variable Naming**: Variáveis como `u`, `e`, `p` no fluxo de checkout.

### Projeto 3: task-manager-api (Python/Flask)
1. **[CRITICAL] Hardcoded Secrets**: `SECRET_KEY` e credenciais SMTP expostas.
2. **[HIGH] Logic in Routes**: Lógica de cálculo de tarefas atrasadas dentro dos Blueprints.
3. **[MEDIUM] Incomplete Error Handling**: Blocos try/except genéricos sem log detalhado.
4. **[MEDIUM] Missing Validations**: Falta de validação rigorosa em tipos de dados de entrada.
5. **[LOW] String Manipulation for Lists**: Campo `tags` tratado como string plana.

---

## 2. Construção da Skill (Seção B)

### Decisões de Design
A skill `refactor-arch` foi desenhada para ser modular e extensível. O arquivo `SKILL.md` orquestra o fluxo em 3 fases, enquanto o conhecimento de domínio reside em arquivos Markdown separados:
- **Modularidade**: Heurísticas, Catálogo e Playbook são arquivos distintos, facilitando a atualização sem alterar a lógica da skill.
- **Segurança**: A Fase 2 exige confirmação explícita do usuário antes de qualquer alteração destrutiva.
- **Abstração**: As heurísticas focam em padrões de código (imports, assinaturas) para permitir que a skill funcione em qualquer linguagem suportada pelo agente.

### Anti-patterns e Tecnologia
- **Catálogo**: Inclui 9 anti-patterns críticos, incluindo detecção de APIs obsoletas (ex: `flask.escape` e `new Buffer()`).
- **Agnosticismo**: A skill utiliza comandos de sistema universais e foca na estrutura de diretórios `src/`, adaptando-se tanto a projetos Flask quanto Express.
- **Desafios**: O maior desafio foi garantir que a refatoração não quebrasse os caminhos de importação. Isso foi resolvido padronizando para **imports relativos** e utilizando um **Composition Root** (`app.py` factory).

---

## 3. Resultados (Seção C)

### Resumo das Auditorias

| Projeto | CRITICAL | HIGH | MEDIUM | LOW | Total |
|---|---|---|---|---|---|
| code-smells-project | 3 | 1 | 2 | 1 | 7 |
| ecommerce-api-legacy | 2 | 3 | 1 | 1 | 7 |
| task-manager-api | 1 | 2 | 1 | 1 | 5 |

### Estrutura Antes/Depois (Exemplo code-smells-project)
**Antes:** Monolito com arquivos na raiz (`app.py`, `models.py`, `controllers.py`).
**Depois:** MVC rigoroso sob `src/` com separação de Blueprints, Models e Config.

### Checklist de Validação Final
- [x] Boot realizado com sucesso nos 3 projetos.
- [x] Endpoints principais respondendo corretamente (Health, Listagem, Relatórios).
- [x] Segredos movidos para arquivos `.env.example` e carregados via ENV.
- [x] Queries SQL parametrizadas em todos os pontos de acesso.
- [x] Lógica de negócio extraída de rotas/models para Controllers/Services.

---

## 4. Como Executar (Seção D)

### Pré-requisitos
- Gemini CLI instalado.
- Python 3.10+ e Node.js 18+ instalados.

### Comandos de Execução
Para testar a refatoração final em cada projeto:

**Projeto 1 (Python):**
```bash
cd code-smells-project
python3 -m src.app
```

**Projeto 2 (Node.js):**
```bash
cd ecommerce-api-legacy
npm install && node src/app.js
```

**Projeto 3 (Python):**
```bash
cd task-manager-api
python3 -m src.app
```

### Invocando a Skill
Caso queira rodar a auditoria novamente em um novo projeto:
1. Copie a pasta `.gemini/skills/refactor-arch/` para a raiz do seu projeto.
2. Execute: `gemini "/refactor-arch"`.

---

## Critérios de Aceite Atingidos

| Critério | Status | Observação |
|---|---|---|
| Fase 1 detecta stack corretamente | 3/3 | Flask e Express identificados. |
| Fase 2 encontra >= 5 findings | 3/3 | Relatórios gerados em `reports/`. |
| Fase 2 inclui CRITICAL/HIGH | 3/3 | SQLi e Secrets detectados. |
| Fase 3 aplicação funciona | 3/3 | Validado via curl nos endpoints principais. |

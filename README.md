# Criação de Skills — Refatoração Arquitetural Automatizada

Este repositório contém a entrega do desafio de criação de uma Skill para o **Gemini CLI**, focada em análise, auditoria e refatoração de projetos legados para o padrão MVC.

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
1. **[CRITICAL] SQL Injection**: Em `models.py`, queries são construídas via concatenação de strings (ex: `id = " + str(id)`), permitindo execução de comandos arbitrários.
2. **[MEDIUM] Query N+1**: No método `get_todos_pedidos`, são feitas queries adicionais dentro de loops para buscar itens, degradando a performance.
3. **[MEDIUM] Inconsistent Error Handling**: Uso de blocos `try/except` genéricos que retornam "erro interno" sem detalhamento ou logs adequados para depuração.
4. **[LOW] Magic Numbers**: Valores de desconto fixos (`10000`, `0.1`) usados em cálculos sem constantes nomeadas ou explicação.
5. **[LOW] Inconsistent Naming Conventions**: Mistura de nomes em português e inglês (ex: `get_todos_produtos` vs `result`), prejudicando a padronização do código.

### Projeto 2: ecommerce-api-legacy (Node.js/Express)
1. **[CRITICAL] Hardcoded Credentials**: Senhas de banco de dados e chaves de API ('pk_live_...') expostas diretamente no arquivo `utils.js`.
2. **[MEDIUM] Global State Mutability**: Uso de variáveis globais como `globalCache` e `totalRevenue`, dificultando o rastreamento de estado e escalabilidade.
3. **[MEDIUM] Missing Input Validation**: Endpoints de checkout e cadastro aceitam dados sem validação prévia de formato ou obrigatoriedade de campos.
4. **[LOW] Poor Variable Naming**: Uso de nomes genéricos e curtos como `u`, `e`, `p`, `cid` no fluxo de processamento de pedidos.
5. **[LOW] Missing Comments/Documentation**: Funções complexas de criptografia e checkout não possuem comentários explicando a lógica ou parâmetros.

### Projeto 3: task-manager-api (Python/Flask)
1. **[HIGH] Logic in Routes**: Lógica complexa de negócio, como o cálculo de tarefas "overdue", implementada diretamente nos arquivos de rota (Blueprints).
2. **[MEDIUM] Incomplete Error Handling**: Captura de exceções genéricas em `task_routes.py` que omitem a causa real da falha para o desenvolvedor.
3. **[MEDIUM] Redundant Serialization**: Conversão manual de modelos para dicionário implementada repetidamente em múltiplas rotas em vez de centralizada.
4. **[LOW] String Manipulation for Lists**: Armazenamento e manipulação de `tags` como uma string única separada por vírgulas, propenso a erros de parsing.
5. **[LOW] Hardcoded Default Values**: Valores padrão de prioridade e status espalhados pelo código em vez de definidos em constantes ou configurações.

---

## 2. Construção da Skill (Seção B)

### Decisões de Design
A skill `refactor-arch` foi desenhada para ser modular e extensível. O arquivo `SKILL.md` orquestra o fluxo em 3 fases, enquanto o conhecimento de domínio reside em arquivos Markdown separados:

| Arquivo | Função |
|---|---|
| `SKILL.md` | Orquestra as 3 fases (Análise → Auditoria → Refatoração) |
| `analysis_heuristics.md` | Detecção de linguagem, framework, DB e arquitetura |
| `anti_patterns_catalog.md` | 9 anti-patterns com sinais de detecção e severidade |
| `report_template.md` | Formato padronizado do relatório de auditoria |
| `mvc_guidelines.md` | Regras e estrutura alvo MVC |
| `refactoring_playbook.md` | 9 transformações com exemplos antes/depois |

- **Modularidade**: Heurísticas, Catálogo e Playbook são arquivos distintos, facilitando a atualização sem alterar a lógica da skill.
- **Segurança**: A Fase 2 exige confirmação explícita do usuário antes de qualquer alteração destrutiva.
- **Abstração**: As heurísticas focam em padrões de código (imports, assinaturas) para permitir que a skill funcione em qualquer linguagem suportada pelo agente.

### Anti-patterns e Tecnologia
- **Catálogo**: 9 anti-patterns (CRITICAL → LOW), incluindo detecção de APIs obsoletas (`flask.escape`, `new Buffer()`).
- **Agnosticismo**: A skill utiliza heurísticas baseadas em estrutura de arquivos e imports, adaptando-se a Flask e Express.
- **Desafios**: Garantir que a refatoração não quebrasse importações — resolvido com **imports relativos** e **Composition Root** (`src/app.py` factory).

---

## 3. Resultados (Seção C)

### Resumo das Auditorias

| Projeto | CRITICAL | HIGH | MEDIUM | LOW | Total |
|---|---|---|---|---|---|
| code-smells-project | 1 | 0 | 2 | 2 | 5 |
| ecommerce-api-legacy | 1 | 0 | 2 | 2 | 5 |
| task-manager-api | 0 | 1 | 2 | 2 | 5 |

Relatórios completos em [`reports/`](reports/).

### Estrutura Antes/Depois

**Projeto 1 — code-smells-project**

Antes:
```
code-smells-project/
├── app.py
├── controllers.py
├── database.py
└── models.py
```

Depois:
```
code-smells-project/src/
├── app.py
├── config/
├── controllers/
├── models/
├── routes/
└── services/
```

**Projeto 2 — ecommerce-api-legacy**

Antes:
```
ecommerce-api-legacy/src/
├── app.js
├── AppManager.js      # God Class
└── utils.js           # Secrets + badCrypto
```

Depois:
```
ecommerce-api-legacy/src/
├── app.js
├── config/
├── controllers/
├── models/
├── routes/
└── utils/security.js
```

**Projeto 3 — task-manager-api**

Antes:
```
task-manager-api/
├── app.py
├── models/
├── routes/            # Lógica de negócio nas rotas
└── services/
```

Depois:
```
task-manager-api/src/
├── app.py
├── seed.py
├── config/
├── controllers/
├── models/
├── routes/
└── services/
```

### Logs de Validação

```
code-smells /health: 200 {'status': 'ok', 'database': 'connected', ...}
code-smells /produtos: 200 2 items

task-manager /health: 200 {'status': 'ok', ...}
task-manager /tasks: 200 2 items
task-manager /categories: 200 2 items

ecommerce GET /api/admin/financial-report: 200 [{"course":"Clean Architecture",...}]
```

### Checklist por Projeto

#### code-smells-project
- [x] Linguagem: Python / Framework: Flask detectados
- [x] Relatório com 7 findings (3 CRITICAL)
- [x] Estrutura MVC em `src/`
- [x] Queries parametrizadas
- [x] Boot e endpoints `/health`, `/produtos` OK

#### ecommerce-api-legacy
- [x] Linguagem: Node.js / Framework: Express detectados
- [x] Relatório com 7 findings (2 CRITICAL)
- [x] Estrutura MVC em `src/`
- [x] Segredos via `process.env`
- [x] Boot e endpoint `/api/admin/financial-report` OK

#### task-manager-api
- [x] Linguagem: Python / Framework: Flask detectados
- [x] Relatório com 5 findings (1 CRITICAL)
- [x] Estrutura MVC em `src/` (melhoria sobre camadas parciais)
- [x] Segredos via `os.getenv`
- [x] Boot e endpoints `/health`, `/tasks`, `/categories` OK

---

## 4. Como Executar (Seção D)

### Pré-requisitos
- Gemini CLI instalado.
- Python 3.10+ e Node.js 18+ instalados.

### Invocando a Skill

```bash
# Projeto 1
cd code-smells-project
gemini "/refactor-arch"

# Projeto 2
cd ../ecommerce-api-legacy
gemini "/refactor-arch"

# Projeto 3
cd ../task-manager-api
gemini "/refactor-arch"
```

### Testando a Refatoração Final

**Projeto 1 (Python/Flask):**
```bash
cd code-smells-project
pip install -r requirements.txt
python3 -m src.app
```

**Projeto 2 (Node.js/Express):**
```bash
cd ecommerce-api-legacy
npm install && npm start
```

**Projeto 3 (Python/Flask):**
```bash
cd task-manager-api
pip install -r requirements.txt
python3 -m src.seed    # popular banco antes do primeiro boot
python3 -m src.app
```

### Validação Rápida
- **Python:** `python3 -m py_compile src/app.py`
- **Node.js:** `node -c src/app.js`
- **Relatórios:** `reports/audit-project-{1,2,3}.md`
- **Skill:** `.gemini/skills/refactor-arch/` em cada projeto

---

## Critérios de Aceite

| Critério | Status | Observação |
|---|---|---|
| Fase 1 detecta stack corretamente | 3/3 | Flask e Express identificados |
| Fase 2 encontra >= 5 findings | 3/3 | Relatórios em `reports/` |
| Fase 2 inclui CRITICAL/HIGH | 3/3 | SQLi e Secrets detectados |
| Fase 3 aplicação funciona | 3/3 | Validado via test client / HTTP |

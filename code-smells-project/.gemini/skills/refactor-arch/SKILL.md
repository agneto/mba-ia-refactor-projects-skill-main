# Refactor Arch Skill

Esta skill automatiza a análise, auditoria e refatoração de projetos legados para o padrão MVC, eliminando anti-patterns e garantindo a qualidade do código.

## Fases da Skill

### Fase 1: Análise de Projeto
**Objetivo:** Detectar stack tecnológica, framework, banco de dados e mapear a arquitetura atual.
**Instruções:**
1. Analise os arquivos do projeto para identificar a linguagem (Python, Node.js, etc.) e o framework (Flask, Express, etc.).
2. Identifique o domínio da aplicação (E-commerce, Task Manager, etc.).
3. Liste as dependências principais.
4. Mapeie a estrutura de arquivos atual.
5. Imprima um resumo estruturado conforme o exemplo no README.md.

**Referência:** `analysis_heuristics.md`

### Fase 2: Auditoria de Arquitetura
**Objetivo:** Identificar anti-patterns e code smells, gerando um relatório detalhado.
**Instruções:**
1. Analise o código-fonte em busca de anti-patterns definidos no catálogo.
2. Classifique cada achado por severidade: CRITICAL, HIGH, MEDIUM, LOW.
3. Identifique o arquivo e a linha exata de cada problema.
4. Gere um relatório de auditoria usando o template padronizado.
5. **PAUSA OBRIGATÓRIA:** Apresente o relatório e peça confirmação do usuário para prosseguir para a Fase 3.

**Referência:** `anti_patterns_catalog.md`, `report_template.md`

### Fase 3: Refatoração para MVC
**Objetivo:** Reestruturar o projeto seguindo o padrão MVC e validar o resultado.
**Instruções:**
1. Proponha uma nova estrutura de diretórios baseada em MVC (Models, Views/Routes, Controllers, Config).
2. Execute a refatoração, aplicando os padrões de transformação do playbook para cada anti-pattern encontrado.
3. Extraia configurações hardcoded para arquivos de configuração ou variáveis de ambiente.
4. Garanta que a lógica de negócio esteja separada da lógica de roteamento e acesso a dados.
5. **Limpeza de Legado:** Remova todos os arquivos e pastas da raiz que foram migrados para `src/`, mantendo apenas arquivos de configuração (ex: `requirements.txt`, `.gitignore`).
6. **Validação:** Verifique se a aplicação inicia corretamente e se os endpoints originais continuam funcionando.

**Referência:** `mvc_guidelines.md`, `refactoring_playbook.md`

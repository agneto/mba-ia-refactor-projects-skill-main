# Heurísticas de Análise de Projeto

Este documento fornece heurísticas para detectar a stack tecnológica, frameworks e banco de dados.

## Linguagem e Framework

- **Python/Flask:**
  - Presença de `requirements.txt` contendo `Flask`.
  - Arquivos `.py` importando `from flask import Flask`.
  - Uso de decoradores como `@app.route("/")`.
- **Node.js/Express:**
  - Presença de `package.json` contendo `express` nas dependências.
  - Arquivos `.js` contendo `require('express')` ou `import express from 'express'`.
  - Uso de `app.get()`, `app.post()`, etc.

## Banco de Dados

- **SQLite:**
  - Importação de `sqlite3`.
  - Strings de conexão ou caminhos terminando em `.db` ou `:memory:`.
- **SQLAlchemy (Python):**
  - Importação de `flask_sqlalchemy` ou `SQLAlchemy`.
- **Mapeamento de Tabelas:**
  - Procure por comandos `CREATE TABLE` ou definições de classes que herdam de `db.Model`.

## Arquitetura Atual

- **Monolítica/Script Único:** Muitos arquivos no diretório raiz, lógica misturada com roteamento.
- **Camadas Parciais:** Presença de pastas como `models`, `routes`, mas com lógica vazando entre elas.
- **God Class:** Arquivos muito grandes (ex: > 300 linhas) concentrando muitas responsabilidades.

## Domínio da Aplicação

- Procure por nomes de tabelas, variáveis e endpoints:
  - `produtos`, `pedidos`, `carrinho` -> E-commerce.
  - `tasks`, `users`, `categories` -> Task Manager.
  - `courses`, `enrollments`, `payments` -> LMS / Educação.

# Template de Relatório de Auditoria

O relatório deve seguir rigorosamente a estrutura abaixo:

================================
ARCHITECTURE AUDIT REPORT
================================
Project: {nome-do-projeto}
Stack:   {linguagem} + {framework}
Files:   {quantidade} analisados | ~{linhas} linhas de código

## Summary
CRITICAL: {n} | HIGH: {n} | MEDIUM: {n} | LOW: {n}

## Findings

### [{SEVERIDADE}] {NOME DO ANTI-PATTERN}
File: {caminho/do/arquivo}:{linha}
Description: {descrição concisa do problema encontrado}
Impact: {consequência técnica ou de negócio}
Recommendation: {o que deve ser feito para corrigir}

... (repetir para cada finding, ordenado por severidade: CRITICAL -> LOW)

================================
Total: {total} findings
================================

Phase 2 complete. Proceed with refactoring (Phase 3)? [y/n]

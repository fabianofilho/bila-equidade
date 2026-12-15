# TODO, bila-equidade

Métrica de equidade BILA/BIANO: biblioteca, demo, fluxograma e paper em LaTeX. Sem trabalho em andamento desde março.

---

## STATUS ATUAL DO ROADMAP

### Concluido e deployado
- [x] **Biblioteca bila_calculator, README bilíngue e notebook de demo** (commits `d839fc6`, `7d3eb59`, `82fe5aa`)
- [x] **Renome do acrônimo em inglês para BIANO** (commit `b561637`)
- [x] **Paper em LaTeX** (commit `17d882f`)
- [x] **Fluxograma com fórmulas e faixas de interpretação** (commits `36fd9ca`, `3c3a79d`)

### EM PROGRESSO (parado aqui, para retomar)
- Nada em andamento.
  - **Como retomar:** `cd ~/Projetos/bila-equidade && git log --oneline | head`

### PROXIMOS PASSOS NA ORDEM
- [ ] **Corrigir o SyntaxError em bila/bila_calculator.py**: linha 154 (e demais ocorrências de \' fora de string); o módulo não importa. Fonte: conferência em 2026-12-15.
- [ ] **Validar o paper e os testes do bila_calculator**: não há testes no repositório; fonte: relatório de auditoria de 2026-12-15.
- [ ] **Decidir sobre a seção local do README**: fonte: relatório de auditoria de 2026-12-15.

---

## INFRA
Sem deploy, CI nem máquina dedicada. Python 3.11+ (README); dependências em requirements.txt.

## HISTORICO
- 2026-12-15: auditoria de estrutura criou TODO.md, BACKLOG.md e CLAUDE.md. Estado anterior: parado desde 18/03.

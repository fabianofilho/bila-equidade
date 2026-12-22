# bila-equidade

## Estado e turno da noite
- Estado: ler TODO.md (EM PROGRESSO, depois PROXIMOS PASSOS NA ORDEM) e BACKLOG.md na raiz antes de agir. A /stop atualiza o TODO.md.
- Turno da noite (/night-review): branch noite/AAAA-MM-DD, relatório NOITE-AAAA-MM-DD.md na raiz, só commit local.
- Push de branch própria e PR em rascunho, quando o Fabiano pediu o trabalho: ok. Push na main, merge, deploy, publicação e envio externo: só com ok explícito dele (no turno da noite, nada disso).
- Segredo, .env e dado de paciente nunca entram em TODO, BACKLOG, CLAUDE.md ou relatório.

## Sobre
Métrica de equidade BILA (Benefício Interseccional Líquido Ajustado), em inglês BIANO, para saúde pública: net benefit por subgrupo interseccional, com razão custo-benefício. Repositório pessoal (fabianofilho/bila-equidade), README bilíngue.

## Comandos
- Instalar: `pip install -r requirements.txt`
- Demo (baixa o dataset Pima por URL, precisa de rede): `PYTHONPATH=. python examples/bila_demo.py`
- Figura do fluxograma: `python generate_flowchart.py` (grava bila_flowchart.png)
- Notebook: examples/BILA_BIANO_Demo.ipynb
- Não há testes automatizados nem build do paper configurado.
- Atenção: bila/bila_calculator.py não importa hoje (SyntaxError na linha 154, aspas escapadas como \' fora de string; conferido com python3). A demo e o notebook dependem dele.

## Estrutura
- bila/bila_calculator.py: calculate_net_benefit, calculate_biano, plot_biano_subgroups
- examples/: bila_demo.py e BILA_BIANO_Demo.ipynb
- paper/biano_paper.tex: paper em LaTeX
- generate_flowchart.py e bila_flowchart.png: figura
- Sem LICENSE no repositório, apesar de o README citar (a conferir)

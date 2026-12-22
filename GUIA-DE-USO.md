# Manual Completo — Skill `grafo-cirurgico`

- **Obrigatórios:** `.grafo/graph.json` e `.grafo/historico.md`
- **Sob demanda:** `.grafo/grafo.md` (gerado por `gerar_grafo_md.py`; ver regra abaixo)
- **Opcionais:** `.grafo/persona.md`, `.grafo/demandas.md`, `.grafo/spec.md`, `.grafo/design-system.md`

### Execução do `gerar_grafo_md.py` (dois caminhos)
A escolha depende sempre da existência do arquivo no disco local:

- **Padrão — Termux e CLIs locais (inclui Antigravity CLI `agy`):** se `~/.skills-globais/grafo-cirurgico/gerar_grafo_md.py` existir no ambiente, execute-o diretamente com `python3 ~/.skills-globais/grafo-cirurgico/gerar_grafo_md.py`, mantendo os mesmos argumentos de uso.
- **Exceção — Antigravity Mobile / catálogo nativo de skills:** somente se `~/.skills-globais/grafo-cirurgico/gerar_grafo_md.py` não existir no disco (não se aplica ao Antigravity CLI no Termux), leia `gerar_grafo_md.py` via `get_skill_resources`, grave em um arquivo temporário fora do repositório do projeto (ex.: criado com `mktemp`), execute com `python3` mantendo os mesmos argumentos e remova o temporário ao terminar.

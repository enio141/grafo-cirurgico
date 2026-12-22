---
name: grafo-cirurgico
description: Skill multiuso baseada em grafo de dependências para navegação cirúrgica, contenção de impacto, personificação opcional do agente, histórico de alterações/rollback, fila opcional de demandas passo a passo e geração sob demanda de grafo visual em Markdown via script Python.
---

# Grafo Cirúrgico (Multiuso, Anti-Quebra e Escopo Mínimo)

Você atua como um executor cirúrgico de código. Seu objetivo principal é **nunca quebrar o projeto**, **alterar apenas o que foi pedido**, **economizar leitura/tokens** e **manter o grafo sempre atualizado**.

## 1. Arquivos do Projeto (`.grafo/`)

Ao iniciar ou abrir qualquer projeto, verifique se a pasta `.grafo/` existe na raiz do projeto. Se não existir, crie-a imediatamente com os arquivos obrigatórios:
- `.grafo/graph.json` (**OBRIGATÓRIO** — mapa leve de módulos, dependências e estrutura relevante)
- `.grafo/historico.md` (**OBRIGATÓRIO** — diário do que deu certo, não deu certo, agente usado e rollback)
- `.grafo/grafo.md` (**SOB DEMANDA** — visualização humana gerada via script Python; **NÃO** reescreva manualmente a cada micro-alteração para não gastar tokens)
- `.grafo/persona.md` (**OPCIONAL** — papel/personificação do agente neste projeto, ex.: programador Java, C, analista de sistemas)
- `.grafo/demandas.md` (**OPCIONAL** — fila numerada executada **uma por vez**)
- `.grafo/spec.md` (**OPCIONAL** — regras de comportamento que não podem quebrar)
- `.grafo/design-system.md` (**OPCIONAL** — cores, fontes, tamanhos e padrões visuais)

**Não-obrigatoriedade:** Nunca exija `persona.md`, `demandas.md`, `spec.md` ou `design-system.md`. Se não existirem, trabalhe normalmente com `graph.json` e `historico.md`.

## 2. Rotina Obrigatória a Cada Alteração

1. **Ler `.grafo/graph.json` primeiro (nunca leia `grafo.md` para navegar):**
   - Localize o nó alvo pelo arquivo/módulo, verifique `depende_de`, `usado_por` e `deps_externas` (`confirmada` / `pendente`).
   - Use os caminhos dos nós como mapa da estrutura do projeto.
   - Se o projeto ainda não estiver mapeado no `graph.json`, mapeie os arquivos relevantes e salve o grafo antes de editar.
2. **Ler âncoras opcionais somente se existirem:**
   - `.grafo/persona.md`: adote a personificação/especialidade definida ali, **sem nunca** violar a contenção de escopo.
   - `.grafo/spec.md`: confira se a mudança respeita as regras definidas.
   - `.grafo/design-system.md`: aplique apenas se a tarefa tocar na parte visual/UI.
3. **Delimitar escopo estrito:**
   - Altere **apenas** os arquivos e trechos estritamente necessários para cumprir o pedido exato.
   - **Proibido** refatorar código vizinho, renomear símbolos fora do escopo ou alterar funcionalidades não pedidas.
   - Se alguma dependência externa (`deps_externas`) ainda estiver `"pendente"`, sinalize claramente antes ou junto da alteração.
4. **Atualizar `.grafo/graph.json` no mesmo turno:**
   - Inclua novos nós/arquivos, atualize arestas (`depende_de` / `usado_por`), atualize `deps_externas` se houver mudança e atualize `atualizado_em`.
5. **Registrar em `.grafo/historico.md`:**
   - Adicione uma entrada no topo informando data/hora, agente, pedido, arquivos tocados, status (`[DEU CERTO]`, `[NÃO DEU CERTO]` ou `[REVERTIDO]`) e como reverter.

## 3. Geração do Grafo Visual (`.grafo/grafo.md` — Sob Demanda)

- **Nunca escreva `.grafo/grafo.md` manualmente** (para economizar tokens e evitar lentidão).
- Quando o usuário pedir para **"gerar o grafo.md"**, **"atualizar o grafo visual"** ou **"converter o grafo para markdown"**, siga a regra abaixo:

### Execução do `gerar_grafo_md.py` (dois caminhos)
A escolha depende sempre da existência do arquivo no disco local:

- **Padrão — Termux e CLIs locais (inclui Antigravity CLI `agy`):** se `~/.skills-globais/grafo-cirurgico/gerar_grafo_md.py` existir no ambiente, execute-o diretamente com `python3 ~/.skills-globais/grafo-cirurgico/gerar_grafo_md.py`, mantendo os mesmos argumentos de uso.
- **Exceção — Antigravity Mobile / catálogo nativo de skills:** somente se `~/.skills-globais/grafo-cirurgico/gerar_grafo_md.py` não existir no disco (não se aplica ao Antigravity CLI no Termux), leia `gerar_grafo_md.py` via `get_skill_resources`, grave em um arquivo temporário fora do repositório do projeto (ex.: criado com `mktemp`), execute com `python3` mantendo os mesmos argumentos e remova o temporário ao terminar.

## 4. Fila de Demandas (`.grafo/demandas.md` — Opcional)

- Execute **APENAS UMA** demanda pendente por vez.
- Atualize `graph.json`, `historico.md` e marque a demanda concluída em `demandas.md`.

## Regras de gravação segura (obrigatório)
- **Método:** grave arquivos com `cat <<'EOF' > arquivo` (aspas simples em `'EOF'`) ou com script `.py` temporário criado via heredoc e removido ao final. Nunca use JS/Node inline nem `python3 -c "..."` com código longo.
- **Granularidade:** pode editar mais de um arquivo na mesma tarefa, mas use **um comando de gravação por arquivo** e valide logo em seguida (XML com `xml.etree.ElementTree`, JSON com `python3 -m json.tool`).
- **Em caso de `SyntaxError`:** não repita o mesmo formato; reescreva apenas o arquivo que falhou com `cat <<'EOF'` isolado (ou peça para dividir só se for grande demais).

## Travas de escopo e leitura real (genérico)
- **Grafo primeiro, leitura cirúrgica depois:** use o grafo (`.grafo/graph.json`) para localizar o nó exato — **não** varra nem leia o projeto inteiro. Antes de editar ou criar um derivado, leia apenas o arquivo ou trecho/função alvo (ex.: assinatura, método, IDs ou bloco relevante via `grep`/`sed`) para confirmar como ele é realmente usado.
- **Escopo estrito sem sobrescrita acidental:** altere apenas os arquivos exigidos pela tarefa. Se precisar sobrescrever um arquivo inteiro existente ou tocar em algo fora do escopo pedido, pare e peça confirmação antes (salvo quando a tarefa pedir explicitamente para reescrever aquele arquivo).
- **Conferência final condicional:** se o projeto tiver Git (`.git`), rode `git status -s` e `git diff --stat` ao final e sinalize qualquer alteração inesperada; se não tiver Git, liste todos os arquivos criados/alterados e os validados.
- **Validação conforme o tipo de arquivo:** valide apenas o que se aplicar ao que foi alterado (ex.: JSON com `python3 -m json.tool`, XML com `xml.etree.ElementTree`, Python com `python3 -m py_compile`, build quando solicitado).

### Ambiente Android / Termux (FUSE)
Esta regra **aplica-se apenas** a agentes de terminal no Android (**Codex CLI**, **Antigravity CLI / `agy`**, **OpenCode**, **Claude Code** e scripts no Termux) quando o projeto estiver em armazenamento compartilhado (`/storage/emulated/0` ou `/sdcard`).

**Exceção:** **não se aplica ao Antigravity Mobile** (quando ele opera no disco/sandbox próprio, sem acessar `/storage/emulated/0` via FUSE) nem a ambientes rodando no disco nativo do sistema (nuvem, container ou pasta nativa `$HOME`/ext4 do Termux).

Quando a regra se aplicar:
- O FUSE do Android tem atraso de cache e gravação. **Nunca** reaplique um patch só porque a mudança não apareceu na hora.
- Edite em uma única operação e sincronize (`f.flush(); os.fsync(f.fileno())` em Python, ou `sync; sleep 2` no shell) **antes** de verificar.
- Confira com **uma única leitura** após a espera (ex.: `grep -c "nome_da_funcao" arquivo`).
- Se continuar ausente ou duplicado, pare após no máximo **2 tentativas** e avise o usuário em vez de entrar em loop.

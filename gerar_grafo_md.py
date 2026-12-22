#!/usr/bin/env python3
import json
import sys
from datetime import datetime
from pathlib import Path


def sanitizar_id(nome: str) -> str:
    return "".join(c if c.isalnum() or c == "_" else "_" for c in nome)


def gerar_markdown(graph_path: Path, out_path: Path) -> None:
    data = json.loads(graph_path.read_text(encoding="utf-8"))
    projeto = data.get("projeto", "Projeto")
    atualizado_em = data.get("atualizado_em", datetime.now().strftime("%Y-%m-%d"))
    agente_pref = data.get("agente_preferido") or "-"
    deps_externas = data.get("deps_externas", [])
    nos = data.get("nos", {})

    linhas = [
        f"# Grafo Visual — {projeto}",
        "",
        f"> Gerado via Python a partir de `graph.json` | Atualizado em: `{atualizado_em}` | Agente preferido: `{agente_pref}`",
        "",
        "## Mapa de Conexões",
        "```mermaid",
        "graph LR",
    ]

    arestas_vistas = set()
    if nos:
        for no_id in nos:
            id_mermaid = sanitizar_id(no_id)
            rotulo = no_id.replace('"', "'")
            linhas.append(f'    {id_mermaid}["{rotulo}"]')
        for no_id, info in nos.items():
            id_origem = sanitizar_id(no_id)
            for dep in info.get("depende_de", []):
                id_alvo = sanitizar_id(dep)
                aresta = (id_origem, id_alvo)
                if aresta not in arestas_vistas:
                    arestas_vistas.add(aresta)
                    linhas.append(f"    {id_origem} --> {id_alvo}")
    else:
        linhas.append("    vazio[Sem nós cadastrados ainda]")

    linhas.extend([
        "```",
        "",
        "## Módulos e Dependências Internas",
        "| Nó | Arquivo | Função | Depende de | Usado por |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ])

    if nos:
        for no_id, info in nos.items():
            arquivo = info.get("arquivo", "-")
            funcao = str(info.get("funcao", "-")).replace("|", "/")
            dep_de = ", ".join(info.get("depende_de", [])) or "-"
            usado_por = ", ".join(info.get("usado_por", [])) or "-"
            linhas.append(f"| `{no_id}` | `{arquivo}` | {funcao} | {dep_de} | {usado_por} |")
    else:
        linhas.append("| - | - | Nenhum módulo mapeado | - | - |")

    linhas.extend([
        "",
        "## Dependências Externas",
        "| Dependência | Status | Observação |",
        "| :--- | :--- | :--- |",
    ])

    if deps_externas:
        for item in deps_externas:
            if isinstance(item, dict):
                nome = item.get("nome", "-")
                status = item.get("status", "pendente")
                obs = str(item.get("obs", "-")).replace("|", "/")
                linhas.append(f"| `{nome}` | `{status}` | {obs} |")
            else:
                linhas.append(f"| `{item}` | `-` | - |")
    else:
        linhas.append("| - | - | Nenhuma dependência externa listada |")

    linhas.append("")
    out_path.write_text("\n".join(linhas), encoding="utf-8")


def main() -> None:
    alvo = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
    if alvo.name == "graph.json" and alvo.is_file():
        graph_path = alvo
        out_path = alvo.parent / "grafo.md"
    elif alvo.name == ".grafo" and alvo.is_dir():
        graph_path = alvo / "graph.json"
        out_path = alvo / "grafo.md"
    else:
        graph_path = alvo / ".grafo" / "graph.json"
        out_path = alvo / ".grafo" / "grafo.md"

    if not graph_path.exists():
        print(f"Arquivo não encontrado: {graph_path}", file=sys.stderr)
        sys.exit(1)

    gerar_markdown(graph_path, out_path)
    print(f"Gerado com sucesso: {out_path}")


if __name__ == "__main__":
    main()

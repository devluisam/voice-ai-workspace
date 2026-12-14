"""Gera os arquivos de snippets a partir de snippets/snippets.json.

Uso:  python scripts/gerar-snippets.py
Saída: snippets/{desenvolvimento,design,negocios,produtividade}.md
       snippets/snippets-wispr.csv  (gatilho,expansão; sem cabeçalho)
Valida os limites documentados da Wispr Flow: gatilho <= 60 caracteres,
expansão <= 4000 caracteres, gatilhos únicos. Sai com código 1 se algo falhar.
"""
import csv
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "snippets"
TITULOS = {
    "desenvolvimento": "Snippets de desenvolvimento",
    "design": "Snippets de design e UX",
    "negocios": "Snippets de negócios e comunicação",
    "produtividade": "Snippets de produtividade e prompts",
}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    dados = json.loads((PASTA / "snippets.json").read_text(encoding="utf-8"))
    itens = dados["snippets"]
    erros = []
    vistos = set()
    for s in itens:
        g = s["gatilho"].strip()
        if len(g) > 60:
            erros.append(f"gatilho com {len(g)} caracteres (> 60): {g}")
        if len(s["expansao"]) > 4000:
            erros.append(f"expansão com {len(s['expansao'])} caracteres (> 4000): {g}")
        if g.lower() in vistos:
            erros.append(f"gatilho repetido: {g}")
        vistos.add(g.lower())
        if s["categoria"] not in TITULOS:
            erros.append(f"categoria desconhecida: {s['categoria']}")
        if not g.lower().startswith("comando "):
            erros.append(f"gatilho sem o prefixo 'comando': {g}")
    if erros:
        print("\n".join(erros))
        return 1

    for cat, titulo in TITULOS.items():
        bloco = [s for s in itens if s["categoria"] == cat]
        linhas = [
            f"# {titulo}",
            "",
            "Gerado por `scripts/gerar-snippets.py` a partir de `snippets.json`. Edite o JSON, não este arquivo.",
            "",
            "Para usar: segure o atalho de ditado e fale o gatilho exatamente como está escrito.",
            "Snippets que terminam com dois-pontos esperam que você continue falando o contexto em seguida.",
            "",
            "| # | Gatilho (fale isto) | Para quê |",
            "|---|---|---|",
        ]
        for i, s in enumerate(bloco, 1):
            linhas.append(f"| {i} | `{s['gatilho']}` | {s['titulo']} |")
        linhas.append("")
        for s in bloco:
            linhas += [f"## {s['titulo']}", "", f"**Gatilho:** `{s['gatilho']}`", "",
                       f"**Expansão** ({len(s['expansao'])} caracteres):", "",
                       "```text", s["expansao"], "```", ""]
        (PASTA / f"{cat}.md").write_text("\n".join(linhas), encoding="utf-8")

    with open(PASTA / "snippets-wispr.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")
        for s in itens:
            w.writerow([s["gatilho"], s["expansao"]])

    contagem = {c: sum(1 for s in itens if s["categoria"] == c) for c in TITULOS}
    print(f"OK: {len(itens)} snippets válidos -> {contagem}")
    print(f"Maior expansão: {max(len(s['expansao']) for s in itens)} caracteres")
    return 0


if __name__ == "__main__":
    sys.exit(main())

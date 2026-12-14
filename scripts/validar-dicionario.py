#!/usr/bin/env python3
"""Valida os dicionários CSV do Wispr Flow (formato oficial de importação).

Regras (docs.wisprflow.ai, "Teach Flow your words with the Dictionary"):
- arquivo .csv, até 3 MB e no máximo 1.000 itens;
- sem linha de cabeçalho;
- cada linha: 1 coluna (termo) ou 2 colunas (erro_de_reconhecimento,grafia_correta);
- mais de 2 colunas não vazias = linha ignorada pelo app;
- palavras com mais de 60 caracteres são ignoradas;
- palavras repetidas são ignoradas (comparação sem diferenciar maiúsculas);
- correspondência por palavra inteira, sem diferenciar maiúsculas.

Regras extras deste projeto:
- UTF-8 sem BOM; fim de linha consistente;
- nenhuma correção cuja única diferença seja maiúsculas/minúsculas;
- nenhuma correção cujo "erro" seja palavra comum do português ou do inglês
  usado no dia a dia (lista PALAVRAS_COMUNS abaixo), nem expressão formada só
  por palavras comuns (salvo EXCECOES_REVISADAS e junções de palavra composta
  como "dash board" -> "dashboard", que só tiram espaços e não mudam sentido);
- arquivo principal entre 600 e 950 linhas; essencial com até 200 linhas e
  contido no principal.

Uso:
    python validar-dicionario.py [principal.csv] [essencial.csv]
Sem argumentos, usa ../dicionario/ relativo a este script.
Código de saída: 0 = tudo certo, 1 = há problema.
"""

from __future__ import annotations

import csv
import io
import re
import sys
from pathlib import Path

LIMITE_ITENS_APP = 1000
LIMITE_BYTES_APP = 3 * 1024 * 1024
LIMITE_CARACTERES = 60
FAIXA_PRINCIPAL = (600, 950)
LIMITE_ESSENCIAL = 200

CABECALHOS_SUSPEITOS = {
    "palavra", "palavras", "termo", "termos", "word", "words", "term", "terms",
    "erro", "correto", "correcao", "correção", "from", "to", "phrase",
    "replacement", "original", "substituicao", "substituição", "entrada", "saida",
}

# Palavras que aparecem em conversa normal (pt-BR e inglês do dia a dia /
# anglicismos comuns na fala). Nenhuma pode ser, sozinha, o "erro" de uma
# correção. Expressões com várias palavras são proibidas quando TODAS as
# palavras estão nesta lista.
PALAVRAS_COMUNS = set(
    """
    a o as os um uma uns umas e é ou de do da dos das no na nos nas em ao aos à às
    pra pro para por pelo pela com sem que se não sim já lá cá aí ai aqui ali dali
    eu tu ele ela nós vós eles elas me te lhe nos você vocês meu minha seu sua
    esse essa isso este esta isto aquele aquela aquilo tá tô to ta né então mas
    mais menos muito pouco bem mal só também ainda agora hoje ontem amanhã
    ser estar ter fazer ir vir ver vi vai vou foi era tem tinha fez faz dar dá
    dizer falar chamar chama chamei puxar puxa empurrar empurra subir sobe
    abrir abre fechar fecha olhar olha vê usar use usa testar teste testes
    rodar roda correr mandar manda enviar pegar pega deixar deixa colocar coloca
    reação reações próximo próxima nuvem nuvens vento ventos ramo ramos galho galhos
    cursor cursores astro astros prisma esquema esquemas código códigos
    base bases super casa sol mar rio rios terra chão céu luz fogo água
    zero um dois três quatro cinco seis sete oito nove dez cem mil
    local locais micro interação interações fila filas tela telas página páginas
    site sites app apps loja lojas venda vendas cliente clientes dinheiro
    pagar paga pago pagamento conta contas nota notas plano planos lista listas
    coisa coisas dia dias hora horas tempo vez vezes ano anos mês semana
    gente pessoa pessoas mundo vida trabalho jogo jogos time times
    bom boa ótimo legal show top massa beleza valeu obrigado oi olá tchau
    temperatura soneto haicai fábula lhama copiloto drible píton expresso
    zap frila moção codecs
    cloud react next view lead push pull check out up in on off open close
    make render remix express neon linear notion motion flow
    the of and is it you my me we go get set run play show stop start time home
    work day live free new now love cool nice good great best yes no ok okay
    hello hi bye thanks please sorry right left back front fast slow big small
    code test bug fix file page web user mail email login sign shop sale store
    data key box link tree light house line side mark board point map road dead
    hot cold cap cut fire chain face hook word book story team job deal cash
    vite astro cursor jason jeison jupiter grok sass dribble dali
    """.split()
)

# Expressões proibidas mesmo que alguma palavra não esteja na lista acima.
EXPRESSOES_PROIBIDAS = {
    "check out", "local host", "super base", "no code", "o auth", "o llama",
    "vi test", "vai test", "vê esse code", "micro interação", "zero shot",
    "cloud desktop", "pagar me", "ri act",
}

# Expressões feitas só de palavras comuns, revisadas e aceitas de propósito.
EXCECOES_REVISADAS = {
    "cloud code": "o usuário usa Claude Code o dia todo (exceção pedida no brief)",
    "open ai": "não aparece em conversa comum em português",
    "nuvem shop": "só aparece como nome da plataforma Nuvemshop",
}


def normalizar(texto: str) -> str:
    return re.sub(r"\s+", " ", texto.strip()).casefold()


def so_juncao(erro: str, correto: str) -> bool:
    """True quando a correção só junta/pontua as mesmas letras ("dash board" -> "dashboard")."""
    limpar = lambda s: re.sub(r"[\s.\-/_]", "", s).casefold()  # noqa: E731
    return limpar(erro) == limpar(correto)


def ler_csv(caminho: Path) -> tuple[list[tuple[int, list[str]]], list[str], dict]:
    problemas: list[str] = []
    info: dict = {}
    if not caminho.exists():
        return [], [f"{caminho.name}: arquivo não encontrado"], info
    if caminho.suffix.lower() != ".csv":
        problemas.append(f"{caminho.name}: extensão deveria ser .csv")
    bruto = caminho.read_bytes()
    info["bytes"] = len(bruto)
    if len(bruto) > LIMITE_BYTES_APP:
        problemas.append(f"{caminho.name}: {len(bruto)} bytes (limite do app: 3 MB)")
    if bruto.startswith(b"\xef\xbb\xbf"):
        problemas.append(f"{caminho.name}: tem BOM UTF-8 (deve ser UTF-8 sem BOM)")
        bruto = bruto[3:]
    try:
        texto = bruto.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [], [f"{caminho.name}: não é UTF-8 válido ({exc})"], info

    crlf = texto.count("\r\n")
    lf_sozinho = texto.count("\n") - crlf
    info["fim_de_linha"] = "CRLF" if crlf and not lf_sozinho else ("LF" if lf_sozinho and not crlf else "misto")
    if crlf and lf_sozinho:
        problemas.append(f"{caminho.name}: fins de linha misturados (CRLF e LF)")
    if texto and not texto.endswith("\n"):
        problemas.append(f"{caminho.name}: última linha sem quebra de linha")

    linhas: list[tuple[int, list[str]]] = []
    leitor = csv.reader(io.StringIO(texto, newline=""))
    for numero, campos in enumerate(leitor, start=1):
        linhas.append((numero, campos))
    return linhas, problemas, info


def validar_arquivo(caminho: Path, faixa: tuple[int, int] | None, maximo: int) -> tuple[dict, list[str]]:
    linhas, problemas, info = ler_csv(caminho)
    nome = caminho.name
    termos = correcoes = 0
    juncoes: list[str] = []
    vistos: dict[str, int] = {}
    entradas: set[tuple[str, ...]] = set()

    if linhas:
        primeira = [normalizar(c) for c in linhas[0][1] if c.strip()]
        if primeira and all(c in CABECALHOS_SUSPEITOS for c in primeira):
            problemas.append(f"{nome}: linha 1 parece cabeçalho ({linhas[0][1]}); o formato não usa cabeçalho")

    for numero, campos in linhas:
        onde = f"{nome}:{numero}"
        if not campos or all(not c.strip() for c in campos):
            problemas.append(f"{onde}: linha vazia")
            continue
        nao_vazios = [c for c in campos if c.strip()]
        if len(campos) > 2:
            problemas.append(f"{onde}: {len(campos)} colunas (máximo 2) -> {campos}")
            continue
        if len(campos) == 2 and len(nao_vazios) == 1:
            problemas.append(f"{onde}: correção com coluna vazia -> {campos}")
            continue
        for c in campos:
            if c != c.strip():
                problemas.append(f"{onde}: espaço sobrando no início/fim de {c!r}")
            if any(ord(ch) < 32 for ch in c):
                problemas.append(f"{onde}: caractere de controle em {c!r}")
            if len(c.strip()) > LIMITE_CARACTERES:
                problemas.append(f"{onde}: {len(c.strip())} caracteres (máximo {LIMITE_CARACTERES}) -> {c!r}")

        chave = normalizar(campos[0])
        if chave in vistos:
            problemas.append(f"{onde}: '{campos[0]}' repetido (já na linha {vistos[chave]})")
        else:
            vistos[chave] = numero
        entradas.add(tuple(normalizar(c) for c in campos))

        if len(campos) == 1:
            termos += 1
            continue

        correcoes += 1
        erro, correto = campos[0].strip(), campos[1].strip()
        erro_n = normalizar(erro)
        if erro_n == normalizar(correto):
            problemas.append(f"{onde}: correção só de maiúsculas/minúsculas '{erro}' -> '{correto}' (inútil: a correspondência ignora caixa)")
        tokens = erro_n.split(" ")
        if erro_n in EXPRESSOES_PROIBIDAS:
            problemas.append(f"{onde}: erro '{erro}' está na lista de expressões proibidas")
        elif len(tokens) == 1 and erro_n in PALAVRAS_COMUNS:
            problemas.append(f"{onde}: erro '{erro}' é palavra comum do dia a dia (seria trocada em conversa normal)")
        elif len(tokens) > 1 and all(t in PALAVRAS_COMUNS for t in tokens) and erro_n not in EXCECOES_REVISADAS:
            if so_juncao(erro, correto):
                # "web hook" -> "webhook": só junta as partes de uma palavra
                # composta em inglês; não muda o sentido de nenhuma frase.
                juncoes.append(erro)
            else:
                problemas.append(f"{onde}: erro '{erro}' é formado só por palavras comuns")

    total = len(linhas)
    if total > LIMITE_ITENS_APP:
        problemas.append(f"{nome}: {total} linhas (limite do app: {LIMITE_ITENS_APP})")
    if total > maximo:
        problemas.append(f"{nome}: {total} linhas (máximo deste arquivo: {maximo})")
    if faixa and not (faixa[0] <= total <= faixa[1]):
        problemas.append(f"{nome}: {total} linhas (faixa esperada: {faixa[0]}-{faixa[1]})")

    resumo = {
        "nome": nome, "linhas": total, "termos": termos, "correcoes": correcoes,
        "bytes": info.get("bytes", 0), "fim_de_linha": info.get("fim_de_linha", "?"),
        "entradas": entradas, "juncoes": juncoes,
    }
    return resumo, problemas


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure") and not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    base = Path(__file__).resolve().parent.parent / "dicionario"
    principal = Path(argv[1]) if len(argv) > 1 else base / "dicionario-wispr-flow.csv"
    essencial = Path(argv[2]) if len(argv) > 2 else base / "dicionario-wispr-flow-essencial.csv"

    r1, p1 = validar_arquivo(principal, FAIXA_PRINCIPAL, LIMITE_ITENS_APP)
    r2, p2 = validar_arquivo(essencial, None, LIMITE_ESSENCIAL)
    problemas = p1 + p2

    fora = sorted(" -> ".join(e) for e in r2["entradas"] - r1["entradas"])
    for item in fora:
        problemas.append(f"{r2['nome']}: entrada '{item}' não existe no arquivo principal")

    print("Validação dos dicionários Wispr Flow")
    print("=" * 40)
    for r in (r1, r2):
        print(f"{r['nome']}")
        print(f"  linhas: {r['linhas']}  |  termos: {r['termos']}  |  correções: {r['correcoes']}")
        print(f"  tamanho: {r['bytes']} bytes  |  fim de linha: {r['fim_de_linha']}")
        if r["juncoes"]:
            print(f"  junções de palavra composta aceitas ({len(r['juncoes'])}): {', '.join(r['juncoes'])}")
    print(f"Palavras comuns vigiadas: {len(PALAVRAS_COMUNS)}  |  exceções revisadas: {', '.join(sorted(EXCECOES_REVISADAS))}")
    print("-" * 40)
    if problemas:
        print(f"FALHOU: {len(problemas)} problema(s)")
        for p in problemas:
            print(f"  - {p}")
        return 1
    print("OK: nenhum problema encontrado")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

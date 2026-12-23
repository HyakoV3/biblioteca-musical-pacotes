#!/usr/bin/env python3
"""Junta os fragmentos fontes/<pacote>/<hino>/letras.json no letras.json único do pacote (fontes/<pacote>/letras.json).

Se existir fontes/<pacote>/pacote.json (campos do pacote extra: `faixaInicio` e `licenca`, ver tools/exemplo/procedencia.py), eles entram no cabeçalho `hinario`.
Cada pasta de hino traz um fragmento (o formato do gerador de pacotes, com um hino cada). Esta etapa os ordena pelo número do hino e prefixa
o caminho do `.ly` com a pasta do hino, para o gerador achar tudo a partir de fontes/<pacote>/.

Uso:  python3 tools/juntar-letras.py                      # SIMULA (padrão): diz o que gravaria, sem gravar
      python3 tools/juntar-letras.py --aplicar            # grava fontes/<pacote>/letras.json (padrão: tradicionais)
      python3 tools/juntar-letras.py --conferir           # não grava: sai com erro se o letras.json único está fora de dia
      python3 tools/juntar-letras.py --pacote natal
"""
import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LEIA = ("Gerado por tools/juntar-letras.py a partir de fontes/<pacote>/<hino>/letras.json (os fragmentos são a fonte de verdade: editar lá e regerar). "
        "O campo `ly` já traz a pasta do hino.")


def juntar(pasta: Path) -> dict:
    """Lê os fragmentos das subpastas de `pasta` e devolve o letras.json único (hinos em ordem de número, sem repetição)."""
    hinario, hinos = None, []
    for frag in sorted(pasta.glob("*/letras.json")):
        dados = json.loads(frag.read_text(encoding="utf-8"))
        if hinario is None:
            hinario = dados["hinario"]
        elif dados["hinario"] != hinario:
            raise SystemExit(f"{frag}: o cabeçalho `hinario` difere do dos outros fragmentos")
        for h in dados["hinos"]:
            hinos.append({**h, "ly": f"{frag.parent.name}/{h['ly']}"})
    if hinario is None:
        raise SystemExit(f"nenhum fragmento em {pasta}/*/letras.json")
    extra = pasta / "pacote.json"
    if extra.is_file():
        hinario = {**hinario, **json.loads(extra.read_text(encoding="utf-8"))}
    hinos.sort(key=lambda h: h["numero"])
    numeros = [h["numero"] for h in hinos]
    if numeros != list(range(1, len(numeros) + 1)):
        raise SystemExit(f"os números dos hinos têm de ser 1..N sem falta nem repetição; achei {numeros}")
    return {"_leia": LEIA, "hinario": hinario, "hinos": hinos}


def texto(dados: dict) -> str:
    return json.dumps(dados, ensure_ascii=False, indent=1) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pacote", default="tradicionais", help="pasta em fontes/ (natal, tradicionais; padrão: tradicionais)")
    ap.add_argument("--aplicar", "--apply", action="store_true", help="grava (sem isto só simula)")
    ap.add_argument("--conferir", action="store_true", help="não grava: sai com erro se estiver fora de dia")
    a = ap.parse_args(argv)
    if a.conferir and a.aplicar:
        ap.error("--conferir só confere e não grava: não combina com --aplicar")
    pasta = RAIZ / "fontes" / a.pacote
    novo = texto(juntar(pasta))
    alvo = pasta / "letras.json"
    atual = alvo.read_text(encoding="utf-8") if alvo.exists() else None
    if a.conferir:
        if atual != novo:
            print(f"{alvo.relative_to(RAIZ)} está fora de dia: rode tools/juntar-letras.py --aplicar", file=sys.stderr)
            return 1
        print(f"{alvo.relative_to(RAIZ)} em dia")
        return 0
    if atual == novo:
        print(f"{alvo.relative_to(RAIZ)} já está em dia")
    elif a.aplicar:
        alvo.write_text(novo, encoding="utf-8")
        print(f"gravei {alvo.relative_to(RAIZ)}")
    else:
        print(f"SIMULAÇÃO: gravaria {alvo.relative_to(RAIZ)} ({len(novo)} caracteres); use --aplicar")
    return 0


if __name__ == "__main__":
    sys.exit(main())

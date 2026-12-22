#!/usr/bin/env python3
"""Confere se um hinario.json gerado tem o formato que o app lê (o "contrato" de docs/FORMATO.md do app). Só LÊ: nunca grava nada.

As mesmas regras de `tests/formato-contrato.test.ts` do app (https://github.com/HyakoV3/biblioteca-musical), que valem para o leitor Rust dele.

Uso:  python3 tools/validar-hinario.py <hinario.json> [mais arquivos ...]
"""
import json
import sys
from pathlib import Path


def _vozes(h: dict) -> list[dict]:
    return [*h.get("vozes", []), *h.get("final", {}).get("vozes", []), *h.get("introducao", {}).get("vozes", [])]


def _inteiro(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _numero(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) != float("inf")


def _erros_do_cabecalho(p: dict) -> list[str]:
    h = p.get("hinario")
    ok = isinstance(h, dict) and all(isinstance(h.get(c), str) and h[c].strip() for c in ("id", "nome")) and (h.get("idioma") is None or str(h["idioma"]).strip())
    return [] if p.get("versao") == 1 and ok else ["cabeçalho: versao 1, hinario.id e hinario.nome em texto"]


def _erros_das_notas(h: dict, rotulo: str) -> list[str]:
    if not isinstance(h.get("titulo"), str) or not h["titulo"].strip() or not h.get("vozes"):
        return [f"{rotulo}: precisa de titulo e de vozes"]
    and_ = h.get("andamento")
    erros = [] if and_ is None or (_inteiro(and_) and 20 <= and_ <= 300) else [f"{rotulo}: andamento fora de 20 a 300"]
    for v in _vozes(h):
        if not isinstance(v.get("nome"), str) or not v["nome"].strip():
            erros.append(f"{rotulo}: voz sem nome")
        for n in v.get("notas", []):
            ok = isinstance(n, list) and len(n) == 3 and _numero(n[0]) and _numero(n[1]) and n[0] >= 0 and n[1] > 0 and _inteiro(n[2]) and 0 <= n[2] <= 127
            if not ok:
                erros.append(f"{rotulo}: nota inválida {n!r}")
    return erros


def _erros_das_vozes(h: dict, rotulo: str) -> list[str]:
    nomes = [v.get("nome") for v in h.get("vozes", [])]
    return [f"{rotulo}: {parte} com vozes de nomes diferentes das do hino" for parte in ("final", "introducao") if parte in h and [v.get("nome") for v in h[parte].get("vozes", [])] != nomes]


def _lista_ok(lista) -> bool:
    if not isinstance(lista, list) or not lista:
        return False
    tempos = [par[0] for par in lista if isinstance(par, list) and len(par) == 2]
    pares = len(tempos) == len(lista) and all(_numero(t) and t >= 0 for t in tempos) and all(b > a for a, b in zip(tempos, tempos[1:]))
    return pares and all(_inteiro(par[1]) and par[1] >= 0 for par in lista)


def _erros_dos_compassos(h: dict, rotulo: str) -> list[str]:
    ruins = [k for k, lista in h.get("compassos", {}).items() if not _lista_ok(lista)]
    return [f"{rotulo}: compassos.{k} precisa ser lista não vazia, de tempos estritamente crescentes e índices inteiros" for k in ruins]


def _erros_da_formula(h: dict, rotulo: str) -> list[str]:
    f = h.get("formula")
    ok = f is None or (isinstance(f, list) and len(f) == 2 and _inteiro(f[0]) and 1 <= f[0] <= 32 and f[1] in (1, 2, 4, 8, 16))
    return [] if ok else [f"{rotulo}: formula fora de numerador até 32 e denominador 1, 2, 4, 8 ou 16"]


def _trecho_ok(t) -> bool:
    return isinstance(t, list) and len(t) == 3 and all(_numero(x) for x in t) and t[0] >= 0 and t[1] < t[2]


def _erros_da_sincronia(h: dict, rotulo: str) -> list[str]:
    erros = []
    for estrofe in [e for parte in h.get("sincronia", {}).values() for e in parte]:
        if not _inteiro(estrofe.get("estrofe")) or estrofe["estrofe"] < 0:
            erros.append(f"{rotulo}: estrofe inválida (0 é o coro)")
        erros += [f"{rotulo}: trecho de sincronia inválido {t!r}" for linha in estrofe.get("linhas", []) for t in linha if not _trecho_ok(t)]
    return erros


REGRAS = (_erros_das_notas, _erros_das_vozes, _erros_dos_compassos, _erros_da_formula, _erros_da_sincronia)


def validar(p) -> list[str]:
    """A lista de problemas do pacote (vazia se ele cumpre o contrato)."""
    if not isinstance(p, dict) or not isinstance(p.get("hinos"), list) or not p["hinos"]:
        return ["precisa de `hinos` (lista não vazia)"]
    numeros = [h.get("numero") if isinstance(h, dict) else None for h in p["hinos"]]
    erros = _erros_do_cabecalho(p)
    if not all(_inteiro(n) and n > 0 for n in numeros) or len(set(numeros)) != len(numeros):
        erros.append("números de hino precisam ser inteiros positivos sem repetição")
    for h in (h for h in p["hinos"] if isinstance(h, dict)):
        rotulo = f"hino {h.get('numero')}"
        erros += [e for regra in REGRAS for e in regra(h, rotulo)]
    return erros


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    total = 0
    for nome in argv:
        try:
            erros = validar(json.loads(Path(nome).read_text(encoding="utf-8")))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
            erros = [f"não foi possível ler ({e})"]
        for e in erros:
            print(f"{nome}: {e}", file=sys.stderr)
        total += len(erros)
    if not total:
        print(f"{len(argv)} arquivo(s) no formato do app")
    return int(bool(total))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

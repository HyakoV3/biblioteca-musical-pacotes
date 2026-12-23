"""Pacote extra de hinos: a faixa de números, a licença do pacote e os créditos por hino (docs/FORMATO.md do app, "Pacotes extras de hinos").

Tudo opcional: um letras.json sem `faixaInicio`, `licenca` nem `creditos` gera o mesmo hinario.json de sempre (o do exemplo embutido no app).

Regras (as mesmas do leitor do app, `src-tauri/src/hinario/`):
- `faixaInicio` (no `hinario` do letras.json, ou `--faixa-inicio` no gerador): o 1º número do bloco do pacote, `k*1000 + 1` com `k >= 1`
  (`tradicionais` = 1001). O hino de número local `n` (1..N nos fragmentos) sai com o número `faixaInicio + n - 1`, e o `hinario.faixa` sai
  `[faixaInicio, faixaInicio + 998]` (o bloco inteiro, que nunca é reaproveitado por outro `id`). São no máximo 999 hinos.
- `hinario.licenca`: texto de até 300 caracteres.
- `hinario.numerado`: opcional, booleano (`false` = o app não mostra o número dos hinos do pacote); vem do `pacote.json` do pacote e vai para o hinario.json como está. Ausente, nada muda.
- `creditos` (por hino): `letra`, `musica`, `traducao`, `edicao` (até 200 caracteres cada), `licenca` (até 80) e `risco` (baixo, medio, alto).
  Campo ausente fica ausente: nada é inventado.
"""
from __future__ import annotations

from .lilypond import ErroFonte

BLOCO = 1000  # cada pacote extra tem um bloco de 999 números: [k*1000 + 1, k*1000 + 999]
MAXIMO_DE_HINOS = BLOCO - 1
TEXTOS = {"letra": 200, "musica": 200, "traducao": 200, "edicao": 200, "licenca": 80}
RISCOS = ("baixo", "medio", "alto")
LIMITE_LICENCA_DO_PACOTE = 300


def _inteiro(x: object) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def validar_faixa_inicio(inicio: object) -> int:
    """O 1º número do bloco: `k*1000 + 1` com `k >= 1`."""
    if not _inteiro(inicio) or inicio < BLOCO + 1 or inicio % BLOCO != 1:
        raise ErroFonte(f"faixaInicio inválida: {inicio!r} (precisa ser k*1000 + 1 com k >= 1, por exemplo 1001)")
    return inicio


def validar_creditos(numero: int, creditos: object) -> None:
    """ErroFonte se `creditos` (de um hino) tem campo desconhecido, texto vazio ou longo demais, ou risco fora de baixo/medio/alto."""
    onde = f"hino {numero}, creditos"
    if not isinstance(creditos, dict):
        raise ErroFonte(f"{onde}: precisa ser um objeto")
    for campo, valor in creditos.items():
        if campo == "risco":
            if valor not in RISCOS:
                raise ErroFonte(f"{onde}.risco: {valor!r} (use {', '.join(RISCOS)})")
        elif campo not in TEXTOS:
            raise ErroFonte(f"{onde}: campo desconhecido {campo!r}")
        elif not isinstance(valor, str) or not valor.strip() or len(valor) > TEXTOS[campo]:
            raise ErroFonte(f"{onde}.{campo}: texto não vazio de até {TEXTOS[campo]} caracteres")


def validar_licenca(licenca: object) -> None:
    if not isinstance(licenca, str) or not licenca.strip() or len(licenca) > LIMITE_LICENCA_DO_PACOTE:
        raise ErroFonte(f"hinario.licenca: texto não vazio de até {LIMITE_LICENCA_DO_PACOTE} caracteres")


def com_faixa(dados: dict, inicio: int | None) -> dict:
    """Os dados do letras.json com os números dos hinos deslocados para a faixa e `hinario.faixa` preenchido.

    `inicio` (de `--faixa-inicio`) vale mais que `hinario.faixaInicio`; sem nenhum dos dois, devolve `dados` como está.
    Valida também `hinario.licenca` e os `creditos` de cada hino.
    """
    cabecalho = {k: v for k, v in dados["hinario"].items() if k != "faixaInicio"}
    if "licenca" in cabecalho:
        validar_licenca(cabecalho["licenca"])
    if "numerado" in cabecalho and not isinstance(cabecalho["numerado"], bool):
        raise ErroFonte(f"hinario.numerado: precisa ser true ou false, achei {cabecalho['numerado']!r}")
    for hino in dados["hinos"]:
        if "creditos" in hino:
            validar_creditos(hino["numero"], hino["creditos"])
    escolhido = inicio if inicio is not None else dados["hinario"].get("faixaInicio")
    if escolhido is None:
        return {**dados, "hinario": cabecalho}
    escolhido = validar_faixa_inicio(escolhido)
    if len(dados["hinos"]) > MAXIMO_DE_HINOS:
        raise ErroFonte(f"{len(dados['hinos'])} hinos não cabem na faixa (no máximo {MAXIMO_DE_HINOS})")
    deslocamento = escolhido - 1
    hinos = [{**h, "numero": h["numero"] + deslocamento} for h in dados["hinos"]]
    return {**dados, "hinario": {**cabecalho, "faixa": [escolhido, escolhido + MAXIMO_DE_HINOS - 1]}, "hinos": hinos}


def com_procedencia(h: dict, dados: dict) -> dict:
    """Junta ao hinario.json do conversor o que o .mscx não carrega: `hinario.licenca`, `hinario.faixa`, `hinario.numerado` e o `creditos` de cada hino."""
    cabecalho = {k: dados["hinario"][k] for k in ("licenca", "faixa", "numerado") if k in dados["hinario"]}
    h["hinario"] = {**h["hinario"], **cabecalho}
    por_numero = {x["numero"]: x.get("creditos") for x in dados["hinos"]}
    for hino in h["hinos"]:
        creditos = por_numero.get(hino["numero"])
        hino.update(creditos and {"creditos": creditos} or {})
    return h

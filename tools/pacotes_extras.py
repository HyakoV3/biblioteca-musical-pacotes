"""Pacotes extras de hinos no índice remoto (`pacotes[]`, docs/FORMATO.md do app, "Pacotes extras de hinos"): montar o item e conferir a forma.

Um item vem de `tools/gerar-pacote-extra.py` (`<id>.item.json`, sem endereço e sem `appMinimo`). O endereço é o do release `<id>-<sha8 do hinário>`;
os dois arquivos do pacote (hinário e partituras) ficam nesse release, cada um com o início do SHA-256 dele no nome.
As regras são as de `pacoteExtra` em src/lib/indice/indice-extras.ts do app: o que não passa o app descarta em silêncio, por isso aqui é erro.
"""
from __future__ import annotations

import re

PREFIXO = "https://github.com/HyakoV3/biblioteca-musical-pacotes/releases/download/"
APP_MINIMO_PADRAO = "1.3.3"  # a PRÓXIMA versão do app, a que traz a função de pacotes extras (a 1.3.2 não a tem): ajuste com --app-minimo-extras
ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,31}$")
RESERVADOS = ("exemplo", "principal")
BLOCO = 1000
SHA256 = re.compile(r"^[0-9a-f]{64}$")
NOME_DE_ARQUIVO = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
LIMITE_PACOTE = 100 * 1024 * 1024  # LIMITE_DO_PACOTE_BYTES em src/lib/indice/indice.ts
CAMPOS = {"id", "nome", "faixa", "hinos", "licenca", "appMinimo", "hinario", "partituras"}


def _inteiro(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _erros_da_faixa(faixa) -> list[str]:
    ok = isinstance(faixa, list) and len(faixa) == 2 and all(_inteiro(x) for x in faixa)
    ok = ok and faixa[0] > BLOCO and (faixa[0] - 1) % BLOCO == 0 and faixa[0] <= faixa[1] <= faixa[0] + BLOCO - 2
    return [] if ok else [f"faixa {faixa!r} inválida (precisa ser [k*1000+1, até k*1000+999] com k >= 1)"]


def _erros_do_arquivo(rotulo: str, p, com_sha8_no_nome: bool = True) -> list[str]:
    """Um objeto `{url, arquivo, bytes, sha256}` do pacote."""
    if not isinstance(p, dict):
        return [f"{rotulo}: precisa ser um objeto"]
    url, arquivo, sha = p.get("url"), p.get("arquivo"), p.get("sha256")
    regras = {
        f"o endereço precisa ser um arquivo do release de {PREFIXO}": isinstance(url, str) and url.startswith(PREFIXO) and not re.search(r"[\x00-\x20\x7f%?#\\@:]", url[len(PREFIXO):]),
        "nome de arquivo inválido": isinstance(arquivo, str) and bool(NOME_DE_ARQUIVO.match(arquivo)),
        "`arquivo` difere do nome no fim do endereço": isinstance(url, str) and str(arquivo) == url.rsplit("/", 1)[-1],
        "SHA-256 inválido": isinstance(sha, str) and bool(SHA256.match(sha)),
        "o nome do arquivo não traz o início do SHA-256": not com_sha8_no_nome or (isinstance(sha, str) and f"-{sha[:8]}." in str(arquivo)),
        f"tamanho inválido (de 1 a {LIMITE_PACOTE:,} bytes)": _inteiro(p.get("bytes")) and 0 < p["bytes"] <= LIMITE_PACOTE,
    }
    return [f"{rotulo}: {regra}" for regra, passou in regras.items() if not passou]


def erros_do_item(item) -> list[str]:
    """Os problemas de um item de `pacotes[]` (vazia se o app o aceitaria)."""
    if not isinstance(item, dict):
        return ["pacote extra: precisa ser um objeto"]
    r = f"pacote {item.get('id')!r}"
    erros = [f"{r}: campo desconhecido {c!r}" for c in sorted(set(item) - CAMPOS)]
    ident = isinstance(item.get("id"), str) and bool(ID.match(item["id"])) and item["id"] not in RESERVADOS
    nome = item.get("nome")
    erros += [] if ident else [f"{r}: id inválido ou reservado"]
    erros += [] if isinstance(nome, str) and nome.strip() and len(nome) <= 60 else [f"{r}: nome em texto de 1 a 60 caracteres"]
    erros += [f"{r}: {e}" for e in _erros_da_faixa(item.get("faixa"))]
    hinos = item.get("hinos")
    erros += [] if hinos is None or (_inteiro(hinos) and 0 < hinos < BLOCO) else [f"{r}: hinos fora de 1 a 999"]
    lic = item.get("licenca")
    erros += [] if lic is None or (isinstance(lic, str) and lic.strip() and len(lic) <= 300) else [f"{r}: licenca em texto de até 300 caracteres"]
    app = item.get("appMinimo")
    erros += [] if app is None or (isinstance(app, str) and re.fullmatch(r"\d+\.\d+\.\d+", app)) else [f"{r}: appMinimo é uma versão X.Y.Z"]
    erros += _erros_do_arquivo(f"{r} hinario", item.get("hinario"))
    if "partituras" in item:
        erros += _erros_do_arquivo(f"{r} partituras", item["partituras"])
    return erros


def _com_url(parte: dict, tag: str) -> dict:
    return {"url": f"{PREFIXO}{tag}/{parte['arquivo']}", **parte}


def montar_item(sem_endereco: dict, app_minimo: str = APP_MINIMO_PADRAO) -> dict:
    """O item de `pacotes[]` a partir do `<id>.item.json` do gerador: põe o `appMinimo` e o endereço do release `<id>-<sha8 do hinário>`. ValueError se não serve."""
    try:
        tag = f"{sem_endereco['id']}-{sem_endereco['hinario']['sha256'][:8]}"
    except (KeyError, TypeError, AttributeError) as e:
        raise ValueError(f"item sem id ou sem hinario.sha256 ({e})") from e
    item = {**{k: v for k, v in sem_endereco.items() if k not in ("hinario", "partituras")}, "appMinimo": app_minimo}
    item["hinario"] = _com_url(sem_endereco["hinario"], tag)
    if "partituras" in sem_endereco:
        item["partituras"] = _com_url(sem_endereco["partituras"], tag)
    erros = erros_do_item(item)
    if erros:
        raise ValueError("; ".join(erros))
    return item


def erros_da_lista(itens) -> list[str]:
    """Os itens um a um e, juntos, `id` e faixa sem repetição (o app mantém só o primeiro de cada)."""
    if not isinstance(itens, list):
        return ["`pacotes` precisa ser uma lista"]
    erros = [e for item in itens for e in erros_do_item(item)]
    ok = [i for i in itens if isinstance(i, dict) and not erros_do_item(i)]
    ids, inicios = [i["id"] for i in ok], [i["faixa"][0] for i in ok]
    return erros + (["pacotes com id repetido"] if len(set(ids)) != len(ids) else []) + (["pacotes com faixa repetida ou sobreposta"] if len(set(inicios)) != len(inicios) else [])

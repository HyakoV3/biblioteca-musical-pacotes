#!/usr/bin/env python3
"""Gera um pacote extra de hinos (natal, tradicionais...) PRONTO PARA RELEASE, numa pasta fora do Git. NÃO publica nada.

Uso:  python3 tools/gerar-pacote-extra.py <pacote> --saida <pasta> [--aplicar]      (sem --aplicar só SIMULA)

Lê fontes/<pacote>/letras.json (junte antes com tools/juntar-letras.py --pacote <pacote> --aplicar; a faixa vem do `faixaInicio` do cabeçalho)
e grava em <pasta>:
  hinario.json, partituras/hino-<n>.svg e hino-<n>-paisagem.svg   com os números da FAIXA (tools/gerar-exemplo.py; precisa do cargo e do verovio)
  publicar/hinario-<id>-<sha8>.json          o hinário, com o início do SHA-256 dele no nome
  publicar/partituras-<id>-<sha8>.zip        o zip reproduzível de partituras (tools/montar-pacote.py), tom Dó, com o início do SHA-256 do zip
  publicar/<id>.item.json                    o item de `pacotes[]` SEM endereço (id, nome, faixa, hinos, licenca, hinario e partituras com arquivo, bytes e sha256);
                                             tools/montar-indice.py --pacote-extra completa o endereço do release `<id>-<sha8 do hinário>`
Valida o hinario.json (tools/validar-hinario.py) e confere que todo hino está dentro da faixa e que todo SVG do zip tem número da faixa.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aplicar import aplicar_ou_simular, flag_aplicar  # noqa: E402
from apoio_testes import carregar_script  # noqa: E402

TOOLS = Path(__file__).resolve().parent
RAIZ = TOOLS.parent


def sha256(dados: bytes) -> str:
    return hashlib.sha256(dados).hexdigest()


def item_do_pacote(hinario: dict, arquivos: dict) -> dict:
    """O item de `pacotes[]` sem endereço. `arquivos` = {"hinario": (nome, bytes), "partituras": (nome, bytes)}."""
    cab = hinario["hinario"]
    item = {"id": cab["id"], "nome": cab["nome"], "faixa": cab["faixa"], "hinos": len(hinario["hinos"])}
    if "licenca" in cab:
        item["licenca"] = cab["licenca"]
    for parte, (nome, dados) in arquivos.items():
        item[parte] = {"arquivo": nome, "bytes": len(dados), "sha256": sha256(dados)}
    return item


def conferir_faixa(hinario: dict, zip_svgs: list[str]) -> list[str]:
    """Problemas: hino fora de `hinario.faixa`, ou SVG do zip com número fora dela."""
    cab = hinario["hinario"]
    faixa = cab.get("faixa")
    if not (isinstance(faixa, list) and len(faixa) == 2):
        return ["o hinario.json não tem hinario.faixa (use faixaInicio no pacote.json do pacote)"]
    dentro = lambda n: faixa[0] <= n <= faixa[1]  # noqa: E731
    erros = [f"hino {h['numero']} fora da faixa {faixa}" for h in hinario["hinos"] if not dentro(h["numero"])]
    for nome in zip_svgs:
        n = int(nome.removeprefix("partituras/hino-").split(".")[0].split("-")[0])
        if not dentro(n):
            erros.append(f"{nome} fora da faixa {faixa}")
    return erros


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pacote", help="pasta em fontes/ (natal, tradicionais)")
    ap.add_argument("--saida", type=Path, required=True, help="pasta de saída (fora do Git)")
    flag_aplicar(ap)
    a = ap.parse_args(argv)
    letras = RAIZ / "fontes" / a.pacote / "letras.json"
    if not letras.is_file():
        print(f"erro: não há {letras} (rode tools/juntar-letras.py --pacote {a.pacote} --aplicar)", file=sys.stderr)
        return 2
    cabecalho = json.loads(letras.read_text(encoding="utf-8"))["hinario"]
    if not aplicar_ou_simular(a.aplicar, f"geraria o pacote {cabecalho['id']} ({cabecalho['nome']}) em {a.saida} e em {a.saida}/publicar"):
        return 0
    gerar = carregar_script("gerar_exemplo", TOOLS / "gerar-exemplo.py")
    montar = carregar_script("montar_pacote", TOOLS / "montar-pacote.py")
    validar = carregar_script("validar_hinario", TOOLS / "validar-hinario.py")
    if gerar.principal(["--fontes", str(letras.parent), "--saida", str(a.saida), "--partituras", "--aplicar"]) != 0:
        return 1
    bruto = (a.saida / "hinario.json").read_bytes()
    hinario = json.loads(bruto)
    if validar.main([str(a.saida / "hinario.json")]) != 0:
        return 1
    pasta = a.saida / "publicar"
    pasta.mkdir(exist_ok=True)
    svgs = montar.coletar_svgs(a.saida / "partituras")
    montar.descartar_paisagens_orfas(svgs)
    provisorio = pasta / "partituras.zip.tmp"
    montar.escrever_zip(provisorio, svgs)
    zip_bytes = provisorio.read_bytes()
    erros = conferir_faixa(hinario, [montar.nome_no_zip(n, p) for n, p in svgs])
    if erros:
        print("\n".join(f"erro: {e}" for e in erros), file=sys.stderr)
        return 1
    id_ = hinario["hinario"]["id"]
    nome_h, nome_z = f"hinario-{id_}-{sha256(bruto)[:8]}.json", f"partituras-{id_}-{sha256(zip_bytes)[:8]}.zip"
    (pasta / nome_h).write_bytes(bruto)
    provisorio.replace(pasta / nome_z)
    item = item_do_pacote(hinario, {"hinario": (nome_h, bruto), "partituras": (nome_z, zip_bytes)})
    (pasta / f"{id_}.item.json").write_text(json.dumps(item, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{nome_h}: {len(bruto):,} bytes, sha256 {sha256(bruto)}\n{nome_z}: {len(zip_bytes):,} bytes, sha256 {sha256(zip_bytes)}\n"
          f"{item['hinos']} hinos, faixa {item['faixa']}; item do índice em {pasta / (id_ + '.item.json')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Pacote extra de hinos: faixa de números, licença e créditos (tools/exemplo/procedencia.py) e o gerador de ponta a ponta."""
import hashlib
import importlib.util
import json
import shutil
import sys
import zipfile
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
RAIZ = TOOLS.parent
sys.path.insert(0, str(TOOLS))
from apoio_testes import carregar_script  # noqa: E402
from exemplo.lilypond import ErroFonte  # noqa: E402
from exemplo.procedencia import com_faixa, com_procedencia, validar_creditos  # noqa: E402

TEM_FERRAMENTAS = shutil.which("cargo") is not None and importlib.util.find_spec("verovio") is not None
CREDITOS = {"letra": "A (1800-1870)", "licenca": "Domínio público", "risco": "medio"}


def _dados(**cab):
    return {"hinario": {"id": "x", "nome": "X", **cab}, "hinos": [{"numero": 1, "creditos": CREDITOS}, {"numero": 2}]}


def test_sem_faixa_nada_muda():
    d = _dados()
    assert com_faixa(d, None) == d


def test_faixa_do_letras_json_e_do_argumento():
    d = com_faixa(_dados(faixaInicio=2001), None)
    assert [h["numero"] for h in d["hinos"]] == [2001, 2002] and d["hinario"]["faixa"] == [2001, 2999] and "faixaInicio" not in d["hinario"]
    assert com_faixa(_dados(faixaInicio=2001), 1001)["hinario"]["faixa"] == [1001, 1999]  # o argumento vale mais


@pytest.mark.parametrize("inicio", [1, 1000, 1002, 2000, 0, -1, True, "1001"])
def test_faixa_invalida(inicio):
    with pytest.raises(ErroFonte):
        com_faixa(_dados(), inicio)


def test_faixa_com_hinos_demais():
    d = {"hinario": {"id": "x", "nome": "X"}, "hinos": [{"numero": n} for n in range(1, 1001)]}
    with pytest.raises(ErroFonte):
        com_faixa(d, 1001)


@pytest.mark.parametrize("ruim", [{"risco": "alto?"}, {"letra": ""}, {"letra": "x" * 201}, {"licenca": "x" * 81}, {"letra": 3}, {"outro": "x"}, "texto"])
def test_creditos_invalidos(ruim):
    with pytest.raises(ErroFonte):
        validar_creditos(1, ruim)


def test_licenca_do_pacote_longa_demais():
    with pytest.raises(ErroFonte):
        com_faixa(_dados(licenca="x" * 301), None)


def test_com_procedencia_junta_licenca_faixa_e_creditos():
    dados = com_faixa(_dados(faixaInicio=1001, licenca="PD"), None)
    h = com_procedencia({"versao": 1, "hinario": {"id": "x", "nome": "X"}, "hinos": [{"numero": 1001}, {"numero": 1002}]}, dados)
    assert h["hinario"] == {"id": "x", "nome": "X", "licenca": "PD", "faixa": [1001, 1999]}
    assert h["hinos"][0]["creditos"] == CREDITOS and "creditos" not in h["hinos"][1]


def test_numerado_vai_para_o_hinario_e_so_aceita_booleano():
    dados = com_faixa(_dados(faixaInicio=1001, numerado=False), None)
    h = com_procedencia({"versao": 1, "hinario": {"id": "x", "nome": "X"}, "hinos": [{"numero": 1001}, {"numero": 1002}]}, dados)
    assert h["hinario"]["numerado"] is False
    with pytest.raises(ErroFonte):
        com_faixa(_dados(numerado="nao"), None)


@pytest.mark.parametrize("pacote,inicio", [("natal", 2001), ("tradicionais", 1001), ("civicos", 3001)])
def test_fontes_reais_tem_faixa_licenca_e_creditos_validos(pacote, inicio):
    gerar = carregar_script("gerar_exemplo", TOOLS / "gerar-exemplo.py")
    alvo = gerar.Alvo(RAIZ / "fontes" / pacote, Path("/nao-grava"))
    d = alvo.dados()
    assert d["hinario"]["faixa"] == [inicio, inicio + 998] and d["hinario"]["licenca"]
    assert [h["numero"] for h in d["hinos"]] == list(range(inicio, inicio + len(d["hinos"])))
    assert all("creditos" in h and h["creditos"]["risco"] in ("baixo", "medio", "alto") for h in d["hinos"])


@pytest.mark.skipif(not TEM_FERRAMENTAS, reason="precisa do cargo e do verovio")
@pytest.mark.parametrize("pacote,inicio", [("natal", 2001), ("tradicionais", 1001), ("civicos", 3001)])
def test_gera_o_pacote_pronto_para_release(tmp_path, pacote, inicio):
    gerar = carregar_script("gerar_pacote_extra", TOOLS / "gerar-pacote-extra.py")
    assert gerar.main([pacote, "--saida", str(tmp_path), "--aplicar"]) == 0
    h = json.loads((tmp_path / "hinario.json").read_text(encoding="utf-8"))
    assert h["versao"] == 1 and h["hinario"]["id"] == pacote and h["hinario"]["faixa"] == [inicio, inicio + 998] and h["hinario"]["licenca"]
    assert [x["numero"] for x in h["hinos"]] == list(range(inicio, inicio + len(h["hinos"])))
    assert all(x["creditos"]["risco"] for x in h["hinos"])
    item = json.loads((tmp_path / "publicar" / f"{pacote}.item.json").read_text(encoding="utf-8"))
    assert item["hinos"] == len(h["hinos"]) and item["faixa"] == h["hinario"]["faixa"]
    for parte in ("hinario", "partituras"):
        arq = tmp_path / "publicar" / item[parte]["arquivo"]
        dados = arq.read_bytes()
        assert len(dados) == item[parte]["bytes"] and hashlib.sha256(dados).hexdigest() == item[parte]["sha256"]
        assert f"-{item[parte]['sha256'][:8]}." in item[parte]["arquivo"]
    with zipfile.ZipFile(tmp_path / "publicar" / item["partituras"]["arquivo"]) as z:
        nomes = z.namelist()
    assert f"partituras/hino-{inicio}.svg" in nomes and len(nomes) == 2 * len(h["hinos"])


def test_simula_sem_aplicar(tmp_path):
    gerar = carregar_script("gerar_pacote_extra", TOOLS / "gerar-pacote-extra.py")
    assert gerar.main(["natal", "--saida", str(tmp_path / "x")]) == 0
    assert not (tmp_path / "x").exists()

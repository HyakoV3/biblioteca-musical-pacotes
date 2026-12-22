"""tools/validar-hinario.py: aceita a saída do conversor (fixture) e recusa o que o app não lê."""
import copy
import json
import sys
from pathlib import Path

import pytest

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from apoio_testes import carregar_script  # noqa: E402

V = carregar_script("validar_hinario", AQUI / "validar-hinario.py")
FIXTURE = AQUI / "mscx2json" / "tests" / "fixtures" / "hinario.json"


def _bom():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def test_a_fixture_do_conversor_e_aceita():
    assert V.validar(_bom()) == []


@pytest.mark.parametrize("mudar, trecho", [
    (lambda p: p.update(versao=2), "cabeçalho"),
    (lambda p: p["hinario"].update(nome=" "), "cabeçalho"),
    (lambda p: p.update(hinos=[]), "hinos"),
    (lambda p: p["hinos"][1].update(numero=1), "números"),
    (lambda p: p["hinos"][0].update(numero=0), "números"),
    (lambda p: p["hinos"][0].update(titulo=""), "titulo"),
    (lambda p: p["hinos"][0].update(andamento=10), "andamento"),
    (lambda p: p["hinos"][0]["vozes"][0]["notas"].append([0, 1, 128]), "nota inválida"),
    (lambda p: p["hinos"][0]["vozes"][0]["notas"].append([0, 0, 60]), "nota inválida"),
    (lambda p: p["hinos"][0]["compassos"].update(normal=[[1.0, 0], [1.0, 1]]), "compassos.normal"),
    (lambda p: p["hinos"][0]["compassos"].update(normal=[]), "compassos.normal"),
    (lambda p: p["hinos"][0].update(formula=[4, 3]), "formula"),
    (lambda p: p["hinos"][0].update(formula=[40, 4]), "formula"),
    (lambda p: p["hinos"][0].update(final={"vozes": [{"nome": "Outra", "notas": []}]}), "vozes de nomes diferentes"),
    (lambda p: p["hinos"][0].update(sincronia={"normal": [{"estrofe": -1, "linhas": []}]}), "estrofe"),
    (lambda p: p["hinos"][0].update(sincronia={"normal": [{"estrofe": 1, "linhas": [[[0.0, 5, 5]]]}]}), "sincronia"),
])
def test_recusa_o_que_o_app_nao_le(mudar, trecho):
    p = copy.deepcopy(_bom())
    mudar(p)
    assert any(trecho in e for e in V.validar(p)), V.validar(p)


def test_a_linha_de_comando_diz_quando_esta_tudo_certo_e_quando_nao(tmp_path, capsys):
    assert V.main([str(FIXTURE)]) == 0
    assert "no formato do app" in capsys.readouterr().out
    ruim = tmp_path / "ruim.json"
    ruim.write_text("não é json", encoding="utf-8")
    assert V.main([str(ruim)]) == 1
    assert "não foi possível ler" in capsys.readouterr().err
    assert V.main([]) == 2

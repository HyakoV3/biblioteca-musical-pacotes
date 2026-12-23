"""O montar-indice.py (I-25): simula por padrão, grava só com --aplicar e o índice sai com os três manifestos do app."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
RAIZ = TOOLS.parent
LIB = RAIZ / "tests" / "fixtures" / "lib"  # cópias dos manifestos do app
SCRIPT = TOOLS / "montar-indice.py"
sys.path.insert(0, str(TOOLS))
from apoio_testes import carregar_script  # noqa: E402


def _rodar(*args, cwd):
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd, capture_output=True, text=True, check=False)


def test_simula_por_padrao(tmp_path):
    saida = tmp_path / "x" / "indice.json"
    r = _rodar("--lib", str(LIB), "--saida", str(saida), cwd=tmp_path)
    assert r.returncode == 0
    assert "Nada foi gravado (simulação)" in r.stdout
    assert not saida.parent.exists()


def test_aplicar_e_apply_gravam_o_indice_dos_manifestos(tmp_path):
    for flag in ("--aplicar", "--apply"):
        saida = tmp_path / flag.strip("-") / "indice.json"
        r = _rodar("--lib", str(LIB), "--saida", str(saida), "--app-minimo", "0.3.37", flag, cwd=tmp_path)
        assert r.returncode == 0, r.stderr
        indice = json.loads(saida.read_text(encoding="utf-8"))
        assert indice["versao"] == 1 and indice["appMinimo"] == "0.3.37"
        assert indice["hinario"] == json.loads((LIB / "hinario/manifesto.json").read_text(encoding="utf-8"))
        assert indice["partituras"] == json.loads((LIB / "partituras/manifesto.json").read_text(encoding="utf-8"))
        assert indice["sons"] == json.loads((LIB / "sons/manifesto.json").read_text(encoding="utf-8"))


def test_recusa_versao_minima_invalida(tmp_path):
    r = _rodar("--lib", str(LIB), "--app-minimo", "abc", "--aplicar", "--saida", str(tmp_path / "i.json"), cwd=tmp_path)
    assert r.returncode == 2 and "X.Y.Z" in r.stderr
    assert not (tmp_path / "i.json").exists()


def test_recusa_manifesto_que_o_app_descartaria(tmp_path):
    import shutil

    mod = carregar_script("montar_indice", SCRIPT)
    lib = tmp_path / "lib"
    for pasta in ("hinario", "partituras", "sons"):
        (lib / pasta).mkdir(parents=True)
        shutil.copy(LIB / pasta / "manifesto.json", lib / pasta / "manifesto.json")
    assert mod.montar(None, lib)["versao"] == 1
    caminho = lib / "hinario" / "manifesto.json"
    original = json.loads(caminho.read_text(encoding="utf-8"))
    for mudanca in ({"url": "https://outro.exemplo/x"}, {"url": original["pacote"]["url"] + "\t"}, {"bytes": True}, {"bytes": 10**10}, {"sha256": "abc"}, {"url": None}):
        caminho.write_text(json.dumps({**original, "pacote": {**original["pacote"], **mudanca}}), encoding="utf-8")
        try:
            mod.montar(None, lib)
        except ValueError:
            continue
        raise AssertionError(f"aceitou {mudanca}")


# ---- pacotes extras de hinos (`pacotes[]`) ----
ITEM = RAIZ / "tests" / "fixtures" / "natal.item.json"  # o que tools/gerar-pacote-extra.py escreve (sem endereço)


def _item():
    return json.loads(ITEM.read_text(encoding="utf-8"))


def test_sem_pacote_extra_o_indice_e_o_de_sempre(tmp_path):
    """Regressão: sem itens o índice só tem os três manifestos (nem a chave `pacotes`), na mesma ordem de sempre."""
    mod = carregar_script("montar_indice", SCRIPT)
    indice = mod.montar("0.3.37", LIB)
    assert list(indice) == ["versao", "appMinimo", "hinario", "partituras", "sons"] and "pacotes" not in indice
    assert mod.montar("0.3.37", LIB, ((), "1.3.3")) == indice
    saida = tmp_path / "i.json"
    r = _rodar("--lib", str(LIB), "--saida", str(saida), "--app-minimo", "0.3.37", "--aplicar", cwd=tmp_path)
    assert r.returncode == 0 and json.loads(saida.read_text(encoding="utf-8")) == indice


def test_pacote_extra_entra_em_pacotes_com_endereco_e_app_minimo(tmp_path):
    saida = tmp_path / "i.json"
    r = _rodar("--lib", str(LIB), "--saida", str(saida), "--pacote-extra", str(ITEM), "--aplicar", cwd=tmp_path)
    assert r.returncode == 0, r.stderr
    indice = json.loads(saida.read_text(encoding="utf-8"))
    base = "https://github.com/HyakoV3/biblioteca-musical-pacotes/releases/download/natal-568be949/"
    (p,) = indice["pacotes"]
    assert p["id"] == "natal" and p["faixa"] == [2001, 2999] and p["appMinimo"] == "1.3.3" and p["hinos"] == 9
    assert p["hinario"] == {"url": base + "hinario-natal-568be949.json", **_item()["hinario"]}
    assert p["partituras"]["url"] == base + "partituras-natal-5d9734e1.zip"
    assert {k: indice[k] for k in ("hinario", "partituras", "sons")} == {k: json.loads((LIB / k / "manifesto.json").read_text(encoding="utf-8")) for k in ("hinario", "partituras", "sons")}
    r = _rodar("--lib", str(LIB), "--saida", str(saida), "--pacote-extra", str(ITEM), "--app-minimo-extras", "1.4.0", "--aplicar", cwd=tmp_path)
    assert json.loads(saida.read_text(encoding="utf-8"))["pacotes"][0]["appMinimo"] == "1.4.0"


@pytest.mark.parametrize("mudanca", [{"id": "exemplo"}, {"id": "N"}, {"faixa": [2001, 3000]}, {"faixa": [1, 999]}, {"faixa": [2002, 2999]}, {"hinos": 1000}, {"nome": ""},
                                     {"licenca": "x" * 301}, {"extra": 1}, {"hinario": {"arquivo": "hinario-natal-00000000.json", "bytes": 5, "sha256": "5" * 64}}])
def test_recusa_item_que_o_app_descartaria(mudanca):
    mod = carregar_script("montar_indice", SCRIPT)
    with pytest.raises(ValueError):
        mod.montar(None, LIB, (({**_item(), **mudanca},), "1.3.3"))


def test_recusa_pacotes_com_mesmo_id_ou_faixa():
    mod = carregar_script("montar_indice", SCRIPT)
    outro = {**_item(), "id": "natal-b"}
    with pytest.raises(ValueError, match="faixa repetida"):
        mod.montar(None, LIB, ((_item(), outro), "1.3.3"))
    with pytest.raises(ValueError, match="id repetido"):
        mod.montar(None, LIB, ((_item(), {**_item(), "faixa": [3001, 3999]}), "1.3.3"))


def test_app_minimo_dos_extras_invalido():
    mod = carregar_script("montar_indice", SCRIPT)
    with pytest.raises(ValueError):
        mod.montar(None, LIB, ((_item(),), "abc"))

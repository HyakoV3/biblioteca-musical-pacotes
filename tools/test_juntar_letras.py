"""juntar-letras: a pasta `_pendentes/` (hino fora do pacote até a prova chegar) não entra no letras.json único."""
import importlib.util
import json
from pathlib import Path

_spec = importlib.util.spec_from_file_location("juntar_letras", Path(__file__).with_name("juntar-letras.py"))
juntar_letras = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(juntar_letras)


def _frag(pasta: Path, numero: int):
    pasta.mkdir(parents=True)
    (pasta / "letras.json").write_text(json.dumps({"hinario": {"id": "x", "nome": "X"}, "hinos": [{"numero": numero, "ly": "a.ly"}]}), encoding="utf-8")


def test_pendentes_fica_de_fora(tmp_path):
    _frag(tmp_path / "um", 1)
    _frag(tmp_path / "_pendentes" / "dois", 2)
    dados = juntar_letras.juntar(tmp_path)
    assert [h["ly"] for h in dados["hinos"]] == ["um/a.ly"]

"""tools/conferir-fixture-do-app.py: igual passa; diferente ou ilegível falha."""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from apoio_testes import carregar_script  # noqa: E402

C = carregar_script("conferir_fixture", AQUI / "conferir-fixture-do-app.py")


def test_copia_igual_passa_mesmo_com_outra_formatacao(tmp_path, capsys):
    copia = tmp_path / "c.json"
    copia.write_text(json.dumps(json.loads(C.FIXTURE.read_text(encoding="utf-8")), indent=2), encoding="utf-8")
    assert C.main([str(copia)]) == 0
    assert "igual" in capsys.readouterr().out


def test_copia_diferente_falha_e_diz_o_que_fazer(tmp_path, capsys):
    copia = tmp_path / "c.json"
    dados = json.loads(C.FIXTURE.read_text(encoding="utf-8"))
    dados["hinos"][0]["titulo"] = "outro"
    copia.write_text(json.dumps(dados), encoding="utf-8")
    assert C.main([str(copia)]) == 1
    assert "copie a fixture nova" in capsys.readouterr().err


def test_ilegivel_ou_sem_argumento_falha(tmp_path, capsys):
    assert C.main([str(tmp_path / "nao-existe.json")]) == 2
    assert C.main([]) == 2

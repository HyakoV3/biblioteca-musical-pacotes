"""Os manifestos (hinário, partituras e sons) e o montar-pacote simulam por padrão e só gravam com `--aplicar` (alias `--apply`).

Prova duas coisas: (1) sem a flag nada é criado nem alterado e a saída avisa "Nada foi gravado (simulação)";
(2) com `--aplicar` e com `--apply` o resultado é byte a byte o esperado (vem de uma montagem independente do script).
"""
import hashlib
import itertools
import json
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from apoio_testes import arvore, carregar_script, nada_gravado  # noqa: E402

AVISO = "Nada foi gravado (simulação)"
GITHUB = "https://github.com/HyakoV3/biblioteca-musical-pacotes/releases/download/x/"


def _rodar(onde, *args):
    """Roda o script de verdade (linha de comando); devolve o processo concluído. `onde` = (script, pasta de trabalho)."""
    script, cwd = onde
    return subprocess.run([sys.executable, str(TOOLS / script), *args], cwd=cwd, capture_output=True, text=True, check=False)


def _foto(pasta: Path):
    """Tudo o que existe sob `pasta` (caminho -> bytes ou None para pasta): para provar que nada mudou."""
    return arvore(pasta, pastas=True)


def _esperado(manifesto):
    return (json.dumps(manifesto, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


# ---------- manifestos do hinário e das partituras (módulo comum manifesto/pacote.py) ----------

CASOS_PACOTE = [
    ("montar-manifesto-hinario.py", "hinario-001.json", json.dumps({"hinario": {"id": "x"}, "hinos": []}).encode(), ()),
    ("montar-manifesto-partituras.py", "partituras-001.zip", b"PK\x03\x04conteudo", ("--tom", "sib")),  # um pacote por tom
]


def _manifesto_esperado(caso):
    script, nome, dados, _ = caso
    entrada = {"url": GITHUB + nome, "arquivo": nome, "bytes": len(dados), "sha256": hashlib.sha256(dados).hexdigest()}
    if "partituras" in script:
        return {"versao": 2, "pacotes": [{"tom": "sib", **entrada}]}
    return {"versao": 1, "pacote": entrada}


@pytest.mark.parametrize("caso", CASOS_PACOTE)
def test_manifesto_de_pacote_simula_sem_a_flag(tmp_path, caso):
    script, nome, dados, extra = caso
    (tmp_path / nome).write_bytes(dados)
    antes = _foto(tmp_path)
    r = _rodar((script, tmp_path), GITHUB + nome, nome, *extra, "--saida", "sub/manifesto.json")
    assert r.returncode == 0, r.stderr
    assert AVISO in r.stdout
    assert f"{len(dados):,} bytes" in r.stdout and hashlib.sha256(dados).hexdigest()[:12] in r.stdout
    nada_gravado((antes, _foto(tmp_path)), tmp_path / "sub")


@pytest.mark.parametrize("caso_e_flag", list(itertools.product(CASOS_PACOTE, ["--aplicar", "--apply"])))
def test_manifesto_de_pacote_grava_igual_com_a_flag(tmp_path, caso_e_flag):
    caso, flag = caso_e_flag
    script, nome, dados, extra = caso
    (tmp_path / nome).write_bytes(dados)
    r = _rodar((script, tmp_path), GITHUB + nome, nome, *extra, "--saida", "sub/manifesto.json", flag)
    assert r.returncode == 0, r.stderr
    assert AVISO not in r.stdout
    esperado = _manifesto_esperado(caso)
    assert (tmp_path / "sub" / "manifesto.json").read_bytes() == _esperado(esperado)


# ---------- manifesto dos sons ----------

URL_SONS = "https://exemplo.invalid/sons-x.zip"


def _dist_falso(raiz: Path, grupos):
    for g in grupos:
        (raiz / g).mkdir(parents=True)
        (raiz / g / f"{g}-mp3.js").write_bytes(b"x" * 10)
        (raiz / g / "manifesto.json").write_text(
            json.dumps({"arquivos": [{"instrumento": g, "arquivo": f"{g}-mp3.js", "bytes": 10, "sha256": "ab" * 32}]}), encoding="utf-8"
        )


def test_manifesto_de_sons_simula_sem_a_flag(tmp_path):
    mod = carregar_script("montar_manifesto_sons", TOOLS / "montar-manifesto-sons.py")
    _dist_falso(tmp_path / "dist", mod.GRUPOS)
    antes = _foto(tmp_path)
    r = _rodar(("montar-manifesto-sons.py", tmp_path), "--dist", "dist", "--saida", "novo/m.json", "--link", f"todos={URL_SONS}")
    assert r.returncode == 0, r.stderr
    assert AVISO in r.stdout
    assert "todos" in r.stdout and "4 arquivo(s)" in r.stdout
    nada_gravado((antes, _foto(tmp_path)), tmp_path / "novo")


@pytest.mark.parametrize("flag", ["--aplicar", "--apply"])
def test_manifesto_de_sons_grava_igual_com_a_flag(tmp_path, flag):
    mod = carregar_script("montar_manifesto_sons", TOOLS / "montar-manifesto-sons.py")
    _dist_falso(tmp_path / "dist", mod.GRUPOS)
    r = _rodar(("montar-manifesto-sons.py", tmp_path), "--dist", "dist", "--saida", "novo/m.json", "--link", f"todos={URL_SONS}", flag)
    assert r.returncode == 0, r.stderr
    assert AVISO not in r.stdout
    arquivos = [{"instrumento": g, "arquivo": f"{g}-mp3.js", "bytes": 10, "sha256": "ab" * 32} for g in mod.GRUPOS]
    esperado = {"versao": 1, "pacotes": [{"id": "todos", "url": URL_SONS, "arquivos": arquivos}]}
    assert (tmp_path / "novo" / "m.json").read_bytes() == _esperado(esperado)


# ---------- montar-pacote ----------

def _svgs(tmp_path: Path) -> Path:
    pasta = tmp_path / "svgs"
    pasta.mkdir()
    for nome in ("hino-1.svg", "hino-1-paisagem.svg", "hino-2.svg"):
        (pasta / nome).write_text(f"<svg>{nome}</svg>", encoding="utf-8")
    return pasta


def test_montar_pacote_sem_aplicar_nao_grava_nada(tmp_path):
    svgs = _svgs(tmp_path)
    antes = _foto(tmp_path)
    r = _rodar(("montar-pacote.py", tmp_path), str(svgs), "nova/pacote.zip")
    assert r.returncode == 0, r.stderr
    assert AVISO in r.stdout and "partituras/hino-1-paisagem.svg" in r.stdout
    nada_gravado((antes, _foto(tmp_path)), tmp_path / "nova")


@pytest.mark.parametrize("flag", ["--aplicar", "--apply"])
def test_montar_pacote_com_a_flag_grava_o_mesmo_zip_sempre(tmp_path, flag):
    svgs = _svgs(tmp_path)
    r = _rodar(("montar-pacote.py", tmp_path), str(svgs), "a/p.zip", flag)
    assert r.returncode == 0, r.stderr
    assert AVISO not in r.stdout
    r = _rodar(("montar-pacote.py", tmp_path), str(svgs), "b/p.zip", "--aplicar")
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "a" / "p.zip").read_bytes() == (tmp_path / "b" / "p.zip").read_bytes()

"""tools/conferir-repositorio.py: fichas com SHA-256, content/ bloqueado, segredos e workflows."""
import hashlib
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from apoio_testes import carregar_script  # noqa: E402

C = carregar_script("conferir_repositorio", AQUI / "conferir-repositorio.py")


def _repo(tmp_path: Path, arquivos: dict[str, str]) -> Path:
    for nome, texto in arquivos.items():
        (tmp_path / nome).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / nome).write_text(texto, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "-f", "."], cwd=tmp_path, check=True)
    return tmp_path


def _sha(texto: str) -> str:
    return hashlib.sha256(texto.encode()).hexdigest()


def test_o_repositorio_de_verdade_esta_em_ordem():
    assert C.conferir(AQUI.parent) == []


def test_ficha_com_o_sha_256_e_aceita(tmp_path):
    raiz = _repo(tmp_path, {"fontes/p/h/a.ly": "musica", "fontes/p/h/ficha.md": f"SHA-256 `{_sha('musica')}`"})
    assert C.conferir(raiz) == []


def test_pasta_com_ly_sem_ficha_e_recusada(tmp_path):
    raiz = _repo(tmp_path, {"fontes/p/h/a.ly": "musica"})
    assert any("falta ficha.md" in e for e in C.conferir(raiz))


def test_ficha_sem_o_sha_do_arquivo_alterado_e_recusada(tmp_path):
    raiz = _repo(tmp_path, {"fontes/p/h/a.ly": "musica nova", "fontes/p/h/ficha.md": f"SHA-256 `{_sha('musica velha')}`"})
    assert any("não está em" in e for e in C.conferir(raiz))


def test_content_e_nomes_de_segredo_sao_recusados(tmp_path):
    raiz = _repo(tmp_path, {"content/hino.txt": "letra de terceiros", "app/release.jks": "x", ".env": "A=1", "docs/ok.md": "x"})
    erros = C.conferir(raiz)
    assert len(erros) == 3 and not any("docs/ok.md" in e for e in erros)


def test_workflow_com_pull_request_target_ou_runner_proprio_e_recusado(tmp_path):
    raiz = _repo(tmp_path, {
        ".github/workflows/a.yml": "on:\n  pull_request_target:\njobs:\n  x:\n    runs-on: ubuntu-24.04\n",
        ".github/workflows/b.yml": "# runs-on: claude-review (comentário não conta)\njobs:\n  x:\n    runs-on: claude-review\n",
        ".github/workflows/claude-code-review.yml": "jobs:\n  r:\n    runs-on: claude-review\n",
    })
    erros = C.conferir(raiz)
    assert len(erros) == 2 and any("a.yml" in e for e in erros) and any("b.yml" in e for e in erros)

#!/usr/bin/env python3
"""Confere as regras de direitos e de segredos deste repositório (público). Só LÊ: nunca grava nada.

1. Toda pasta de `fontes/` que tem partitura (`.ly`) tem `ficha.md`, e a ficha traz o SHA-256 de cada `.ly` da pasta (a prova de que a cópia não foi alterada).
2. `content/` (letras e partituras de terceiros, só locais) nunca é versionado.
3. Nenhum arquivo versionado tem cara de chave ou segredo (`.jks`, `.keystore`, `.pem`, `.p12`, `.env`, `id_rsa`...).
4. Os workflows não usam `pull_request_target` nem o runner próprio `claude-review` em jobs que não sejam o da revisão automática.

Uso:  python3 tools/conferir-repositorio.py        (na raiz do repositório; usa `git ls-files`)
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NOMES_DE_SEGREDO = re.compile(r"(\.jks|\.keystore|\.pem|\.p12|\.pfx|\.key|^\.env(\..*)?|^id_(rsa|ed25519|ecdsa)(\.pub)?|\.kdbx)$", re.IGNORECASE)
WORKFLOWS_DE_REVISAO = {"claude-code-review.yml", "claude-resolve-threads.yml"}  # os únicos que podem usar o runner `claude-review`


def versionados(raiz: Path) -> list[str]:
    """Os caminhos que o Git versiona (relativos à raiz)."""
    saida = subprocess.run(["git", "ls-files", "-z"], cwd=raiz, capture_output=True, check=True).stdout
    return [p for p in saida.decode("utf-8").split("\0") if p]


def erros_das_fichas(raiz: Path, arquivos: list[str]) -> list[str]:
    erros = []
    pastas = sorted({str(Path(a).parent) for a in arquivos if a.startswith("fontes/") and a.endswith(".ly")})
    for pasta in pastas:
        ficha = raiz / pasta / "ficha.md"
        if not ficha.is_file():
            erros.append(f"{pasta}: falta ficha.md (procedência, licença e SHA-256 de cada .ly)")
            continue
        texto = ficha.read_text(encoding="utf-8")
        for ly in sorted(a for a in arquivos if a.startswith(pasta + "/") and a.endswith(".ly") and "/" not in a[len(pasta) + 1:]):
            sha = hashlib.sha256((raiz / ly).read_bytes()).hexdigest()
            if sha not in texto:
                erros.append(f"{ly}: o SHA-256 {sha} não está em {pasta}/ficha.md (arquivo alterado ou ficha desatualizada)")
    return erros


def erros_de_direitos_e_segredos(arquivos: list[str]) -> list[str]:
    erros = [f"{a}: content/ guarda texto de terceiros e nunca é versionado" for a in arquivos if a.startswith("content/")]
    return erros + [f"{a}: nome de arquivo de chave ou segredo" for a in arquivos if NOMES_DE_SEGREDO.search(Path(a).name)]


def erros_dos_workflows(raiz: Path, arquivos: list[str]) -> list[str]:
    erros = []
    for a in (a for a in arquivos if re.fullmatch(r"\.github/workflows/[^/]+\.ya?ml", a)):
        texto = "\n".join(l for l in (raiz / a).read_text(encoding="utf-8").splitlines() if not l.lstrip().startswith("#"))
        if re.search(r"(?m)^\s*(-\s*)?pull_request_target\s*:?\s*$|\[[^\]]*pull_request_target[^\]]*\]", texto):  # o gatilho, não a palavra num texto
            erros.append(f"{a}: pull_request_target não é permitido (repositório público)")
        if re.search(r"runs-on:.*claude-review", texto) and Path(a).name not in WORKFLOWS_DE_REVISAO:
            erros.append(f"{a}: o runner próprio claude-review só serve à revisão automática; use runner hospedado (ubuntu-24.04)")
    return erros


def conferir(raiz: Path) -> list[str]:
    arquivos = versionados(raiz)
    return erros_das_fichas(raiz, arquivos) + erros_de_direitos_e_segredos(arquivos) + erros_dos_workflows(raiz, arquivos)


def main() -> int:
    erros = conferir(RAIZ)
    print("\n".join(f"erro: {e}" for e in erros), file=sys.stderr, end="\n" * bool(erros))
    if not erros:
        print("repositório em ordem (fichas, direitos, segredos e workflows)")
    return int(bool(erros))


if __name__ == "__main__":
    sys.exit(main())

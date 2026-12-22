#!/usr/bin/env python3
"""Confere que a cópia da saída do conversor que o app lê (src-tauri/tests/fixtures/hinario-conversor.json) é igual à fixture daqui
(tools/mscx2json/tests/fixtures/hinario.json), que o teste do conversor regenera. Só LÊ.

Se o conversor mudar o formato, o teste do conversor exige a fixture nova (`BM_REGERAR_FIXTURE=1 cargo test a_saida_do_conversor`); este script avisa
quando a cópia do app ficou para trás, e o app precisa receber a fixture nova na mesma mudança.

Uso:  python3 tools/conferir-fixture-do-app.py <hinario-conversor.json do app>
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FIXTURE = AQUI / "mscx2json" / "tests" / "fixtures" / "hinario.json"


def iguais(a: Path, b: Path) -> bool:
    return json.loads(a.read_text(encoding="utf-8")) == json.loads(b.read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        ok = iguais(FIXTURE, Path(argv[0]))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        print(f"erro: não foi possível ler ({e})", file=sys.stderr)
        return 2
    if not ok:
        print(f"erro: {argv[0]} difere de {FIXTURE.relative_to(AQUI.parent)}: copie a fixture nova para o app", file=sys.stderr)
        return 1
    print("a fixture do app é igual à do conversor")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

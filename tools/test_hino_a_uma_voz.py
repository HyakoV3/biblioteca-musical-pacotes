"""Hino a UMA voz (uníssono, como os hinos cívicos): o MusicXML sai só com a pauta de sol e o hinário traz uma voz só."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from exemplo.montagem import preparar, vozes_do_hino  # noqa: E402

LY = r"""\version "2.24.0"
Melodia = { \time 2/4 \key f \major \partial 4 c'4 | f'8. e'16 f'8. g'16 | a'4 r | f'2 \bar "|." }
"""
HINO = {"numero": 1, "titulo": "Teste", "letrista": "X", "compositor": "Y", "ly": "t.ly", "vozes_ly": ["Melodia"], "andamento": 120,
        "estrofes": [["Ou- vi- ram do Y- pi-", "ran"]]}


def _pasta(tmp_path: Path) -> Path:
    (tmp_path / "t.ly").write_text(LY, encoding="utf-8")
    return tmp_path


def test_uma_voz_le_a_melodia_com_compasso_e_armadura(tmp_path):
    vozes = vozes_do_hino(HINO, _pasta(tmp_path))
    assert len(vozes) == 1 and vozes[0].compasso == (2, 4) and vozes[0].armadura == ("f", "major")


def test_musicxml_de_uma_voz_tem_so_a_pauta_de_sol(tmp_path):
    mscx, xml = preparar(HINO, _pasta(tmp_path))
    raiz = ET.fromstring(xml)
    assert raiz.findtext(".//attributes/staves") == "1"
    assert [c.findtext("sign") for c in raiz.iter("clef")] == ["G"]
    assert {n.findtext("staff") for n in raiz.iter("note")} == {"1"}
    assert mscx.count("<Staff id=") == 2  # uma <Part> e uma <Staff>
    assert "<trackName>Soprano</trackName>" in mscx


def test_hino_a_uma_voz_escreve_sustenido_bemol_e_bequadro_fora_da_armadura(tmp_path):
    ly = r"""Melodia = { \time 4/4 \key f \major b'4 b'4 fis'4 fis'4 | b'4 bes'4 fis'4 f'4 | c''4 cis''4 cis''4 c''4 }"""
    (tmp_path / "t.ly").write_text(ly, encoding="utf-8")
    hino = {**HINO, "estrofes": [["a a a a a a a a a a a a"]]}
    _, xml = preparar(hino, tmp_path)
    acidentes = [(n.findtext("pitch/step"), n.findtext("accidental")) for n in ET.fromstring(xml).iter("note")]
    # armadura de fá: si bemol. B (ly `b'`) é si natural, escrito: natural na 1ª vez; a 2ª está no compasso e vale; fá sustenido idem
    assert acidentes[:4] == [("B", "natural"), ("B", None), ("F", "sharp"), ("F", None)]
    # no compasso seguinte o acidente deixa de valer e o si bemol, depois de um si natural, pede o bemol de novo
    assert acidentes[4:8] == [("B", "natural"), ("B", "flat"), ("F", "sharp"), ("F", "natural")]
    assert acidentes[8:] == [("C", None), ("C", "sharp"), ("C", None), ("C", "natural")]

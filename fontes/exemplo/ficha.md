# Ficha: fontes do pacote de exemplo (5 hinos, domínio público)

Fontes do pacote que o app embute (`src-tauri/exemplo/` do repositório do app). A procedência completa (edição, digitador, página da peça, letra e edição citada, traduções recusadas, escolhas editoriais) está na seção "Pacote de exemplo embutido" de [`docs/licencas-de-terceiros.md` do app](https://github.com/HyakoV3/biblioteca-musical/blob/main/docs/licencas-de-terceiros.md), que também é o crédito exibido no app. Esta ficha guarda a prova do que está **neste** repositório: os `.ly` do Mutopia Project, sem alteração.

Licença das cinco edições: **Public Domain** (a página da peça do Mutopia e `copyright = "Public Domain"` no arquivo; verificado em 2026-11-26). Risco: a harmonização de cada edição não tem autoria provada (ver a seção do app).

| N | Arquivo | Edição | SHA-256 |
|---|---|---|---|
| 1 | `ein_feste_burg.ly` | Mutopia, "Ein' Feste Burg (hymntune)", Steve Dunlop, 2008 (id 1237) | `db6a3526fb4b3114adb5f97884bf486d81d4be656391260b17bb54a8ec2b2263` |
| 2 | `stille_nacht.ly` | Mutopia, "Stille Nacht (hymntune)", Steve Dunlop, 2008 (id 1295) | `41ac15027dc4626bd7d18beae68ef8a23fe2359e5f6ac618d5a2366e81aa4151` |
| 3 | `nicaea.ly` | Mutopia, "Nicaea (hymntune)", Steve Dunlop, 2008 (id 1284), sem o descanto de Jack den Haan | `dfb2f95db15dee1423ec51d5d5d48df7d0e892984fd4d011508c1a35a70b6890` |
| 4 | `new_britain.ly` | Mutopia, "New Britain (hymntune)", Steve Dunlop, 2008 (id 1283) | `98d91c76395a37fd0379896f6fee83f61386de08dd544ef188bc98251c513f4c` |
| 5 | `ode.ly` | Mutopia, "Ode to Joy", Peter Chubb, 2009 (id 528) | `a0c865aa9f71221605362622d281405071e0734540e86ce131131757cc803a71` |

`letras.json`: a letra (domínio público: Luther, Mohr, Heber, Newton e Schiller, nas edições datadas citadas na seção do app) alinhada às notas pelo responsável. `mscx/` e `musicxml/` são gerados por `tools/gerar-exemplo.py` (o teste `tools/test_gerar_exemplo.py` confere que estão em dia com as fontes).

# Biblioteca Musical — pacotes

Pacotes opcionais baixados pelo app [Biblioteca Musical](https://github.com/HyakoV3/biblioteca-musical). Este repositório guarda os pacotes de **sons gravados**, o **hinário** e as **partituras**; o app confere o tamanho e o SHA-256 de cada arquivo antes de instalar.

## Sons gravados

`sons-<sha8>.zip` (anexo do Release): 16 arquivos `<instrumento>-mp3.js` (notas MIDI 30 a 86, MP3 mono a 80 kbps), renderizados do banco **GeneralUser GS v2.0.3** de S. Christian Collins, sem reverb nem coro. O banco permite uso livre, inclusive comercial, e a modificação e redistribuição do banco e do seu empacotamento; veja [`LICENSE-GeneralUser-GS.txt`](LICENSE-GeneralUser-GS.txt). Site do autor: <http://www.schristiancollins.com>.

Instrumentos: drawbar_organ, alto_sax, bassoon, clarinet, flute, oboe, recorder, tenor_sax, french_horn, trombone, trumpet, tuba, cello, contrabass, viola, violin.

Conferir o download: `sha256sum -c SHA256SUMS`.

## Hinário e partituras

Também são releases deste repositório (o app confere o tamanho e o SHA-256 de cada arquivo, que vêm no manifesto dele, antes de instalar):

- **Hinário:** `hinario-<sha8>.json` (formato em [`docs/FORMATO.md` do app](https://github.com/HyakoV3/biblioteca-musical/blob/main/docs/FORMATO.md)). O atual, o que o app aponta, é `hinario-0b228d0e` (486 hinos: os 480 do hinário e os coros 1 a 6; é o `7cfb32af` mais o campo `formula`, I-68). Os anteriores (`hinario-7cfb32af`, `hinario-a9db801e`, `hinario-24d768fa` e os mais antigos) continuam publicados para as versões do app que ainda os baixam. **Atenção:** o GitHub marca como "Latest" o `hinario-7cfb32af`, não o atual; o app usa o endereço com a tag (`.../releases/download/hinario-0b228d0e/...`), então isso não importa para ele, mas não confie no selo "Latest".
- **Partituras (SVG, um zip por tom):** as atuais, com os coros 1 a 6 (2026-12-08), são `partituras-c653fd27` (Dó), `partituras-re-5c2191b6`, `partituras-mib-2s-2e8a1932`, `partituras-fa-44799f94`, `partituras-sol-83960f36`, `partituras-la-11649642` e `partituras-sib-d68faf82`. As anteriores (a série de 2026-12-05: `partituras-749eef25`, `partituras-re-d6b04a16`, `partituras-mib-2s-a0bc817e`, `partituras-fa-0299ca5a`, `partituras-sol-4ba52065`, `partituras-la-a822edc0` e `partituras-sib-aa53fee7`; e a de antes: `partituras-fcb6ca0f`, `partituras-re-fefb918c`, `partituras-mib-2s-8e129ea7`, `partituras-fa-295e1430`, `partituras-sol-c2fe6100`, `partituras-la-e462f089` e `partituras-sib-b31cec3e`) continuam publicadas para as versões do app que ainda as baixam.

Cada release traz o SHA-256 do arquivo nas notas. Para conferir um download: `sha256sum <arquivo>` e comparar com o valor das notas. O nome de um arquivo publicado nunca é reaproveitado: conteúdo novo sai com nome novo (o início do SHA-256 vai no nome).

São transcrições de terceiros.

## Índice

O release `indice` (`indice.json`, lido pelo app uma vez por dia) junta os três manifestos do app e aponta para o que está atual. É montado por `tools/montar-indice.py` e publicado à mão.

## Estrutura do repositório

```
README.md                       este arquivo
LICENSE-GeneralUser-GS.txt      licença do banco de sons
requirements.txt                pytest, numpy e verovio (versão fixada) para os scripts e os testes
rust-toolchain.toml             a versão do Rust do conversor e do CI
fontes/<pacote>/<hino>/         fontes de domínio público com ficha de prova (fontes/natal e fontes/tradicionais; fontes/exemplo é o pacote embutido no app; ver fontes/README.md)
docs/                           dominio-publico/ e ideia-dominio-publico.md (pesquisa das fontes), pacote-do-hinario.md, pacote-de-partituras.md, pacote-de-sons.md, pacote-de-exemplo.md, correcoes-da-letra.md,
                                como-gerar-e-publicar.md (passo a passo) e licencas-de-terceiros.md
tools/                          scripts que geram, montam e conferem (simulam por padrão: só gravam com --aplicar)
  gerar-exemplo.py, exemplo/    gerador de pacotes de hinos de domínio público (.ly + letras.json -> hinario.json e SVG)
  gerar-partituras.py, partituras/   MusicXML -> SVG (Verovio), um por hino e por orientação
  mscx2json/                    conversor MuseScore -> hinario.json (Rust; compila no CI)
  montar-pacote.py, montar-manifesto-*.py, montar-indice.py   zip reproduzível, manifestos e índice
  preparar-sons.py, baixar-sons-*, smplr.py, renderizar-banco.mjs, analisar-timbres.py, timbres/   pipeline de sons e timbres
  verificar-manifestos.py       confere os manifestos do app (forma e, com --rede, as releases)
  validar-hinario.py            confere se um hinario.json tem o formato que o app lê
  conferir-fixture-do-app.py    a saída congelada do conversor é a mesma aqui e no app
  conferir-repositorio.py       fichas com SHA-256, content/ bloqueado, nenhum segredo, workflows seguros
  juntar-letras.py, verificar-compassos.py, aplicar.py, apoio_testes.py, test_*.py
tests/fixtures/                 cópias dos manifestos do app e das fontes TypeScript que os testes de timbre leem (congeladas)
.github/workflows/              ci.yml (a cada PR), manifestos.yml (sob demanda e semanal) e a revisão automática
saida/, dist-sons/, sons-fonte/, content/   gerados ou locais, ignorados pelo Git
```

`content/` guarda letras e partituras de **terceiros** usadas só na geração local (o pipeline de pós-edição do hinário): nunca é versionado (este repositório é público; o `conferir-repositorio.py` e o CI recusam qualquer arquivo ali).

## Como gerar e publicar

Passo a passo em [`docs/como-gerar-e-publicar.md`](docs/como-gerar-e-publicar.md). Em resumo: gere em pasta temporária, confira o formato, monte o zip e o manifesto (tudo simulado até `--aplicar`), publique o release **à mão** com nome novo (`<tipo>-<sha8>`), copie o manifesto para o app e confira com `tools/verificar-manifestos.py --rede`.

## CI

`.github/workflows/ci.yml` roda a cada PR em runner hospedado (`ubuntu-24.04`, só leitura, sem segredos): `pytest tools`, `cargo fmt/clippy/test` do conversor, a geração do exemplo, do `natal` e dos `tradicionais` com a validação do formato (`tools/validar-hinario.py`), a igualdade da fixture do conversor com a cópia que o app lê (`tools/conferir-fixture-do-app.py`), a forma dos manifestos do app e as regras de direitos e segredos. `manifestos.yml` (sob demanda e toda segunda) confere na rede, contra as releases, o tamanho e o SHA-256 que os manifestos do app declaram. Nenhum workflow publica ou altera release.

Testes locais: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python -m pytest tools` (precisa do `cargo`, na versão de `rust-toolchain.toml`). Os scripts de timbre leem e gravam o checkout do app: aponte `BIBLIOTECA_APP` (padrão: a pasta irmã `biblioteca-musical`).

### Regras

- **Nunca** alterar nem apagar os assets de um release já publicado: versões antigas do app ainda os baixam. Conteúdo novo sai com nome novo (`<tipo>-<sha8>`).
- Só entra aqui o que for de domínio público com ficha ou o que não tem texto de terceiros. Sem chaves nem segredos.
- Os manifestos do app (`src/lib/*/manifesto.json`) são atualizados à mão, depois de publicar o release; o app os confere com `tools/verificar-manifestos.py` (cópia aqui).
- Scripts que gravam simulam por padrão e só gravam com `--aplicar` (ou `--apply`).

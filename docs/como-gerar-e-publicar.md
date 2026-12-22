# Como gerar e publicar um pacote (passo a passo)

Este guia descreve o caminho de ponta a ponta. **Nada aqui publica sozinho:** os scripts simulam por padrão (só gravam com `--aplicar`) e os workflows deste repositório nunca criam nem alteram releases. A publicação é um ato manual, de quem administra o repositório.

Regras que valem em todos os passos:

- **Nunca** altere nem apague os assets de um release existente (versões antigas do app ainda os baixam) e nunca reaproveite um nome de arquivo: o conteúdo novo sai com nome novo (`<tipo>-<sha8>`, os 8 primeiros caracteres do SHA-256).
- Só entra no Git o que é de domínio público com ficha (`fontes/`). Letras, partituras e áudio de terceiros ficam em `content/` (ignorado pelo Git) ou fora do repositório, **nunca** commitados: o repositório é público.
- Sem chaves nem segredos. O CI usa só o `GITHUB_TOKEN` padrão, somente leitura.

## 0. Preparar o ambiente

```sh
git clone https://github.com/HyakoV3/biblioteca-musical-pacotes && cd biblioteca-musical-pacotes
git clone https://github.com/HyakoV3/biblioteca-musical ../biblioteca-musical      # o app: manifestos e formato (docs/FORMATO.md)
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
rustup toolchain install                                                          # a versão de rust-toolchain.toml (conversor)
.venv/bin/python -m pytest tools                                                  # tudo verde antes de começar
```

Para partituras a partir de MuseScore falta ainda o MuseScore 4 (externo, só para gerar).

## 1. Pacote de hinos de domínio público (fontes com ficha)

1. Crie `fontes/<pacote>/<hino>/` com o `.ly` **sem alteração** (por exemplo do Mutopia Project), um fragmento `letras.json` e a `ficha.md` (procedência, licença, SHA-256 do `.ly`, o que falta provar). Sem ficha com o SHA-256 de cada `.ly`, `tools/conferir-repositorio.py` e o CI recusam.
2. `python3 tools/juntar-letras.py --aplicar` junta os fragmentos no `letras.json` único do pacote.
3. Gere numa pasta temporária (simula sem `--aplicar`):

```sh
.venv/bin/python tools/gerar-exemplo.py --fontes fontes/<pacote> --saida /tmp/<pacote> --id <pacote> --nome "Nome do pacote" --partituras --aplicar
.venv/bin/python tools/validar-hinario.py /tmp/<pacote>/hinario.json     # o formato que o app lê
```

O resultado é `hinario.json` e `partituras/hino-N.svg` e `hino-N-paisagem.svg`. Os SVG têm ids aleatórios do Verovio: duas execuções dão o mesmo desenho, não os mesmos bytes.

## 2. Hinário próprio (a partir de MuseScore, conteúdo local)

1. Os `.mscx` ficam fora do Git (por exemplo em `content/`). Converta: `cargo run --release --manifest-path tools/mscx2json/Cargo.toml -- --id <id> --nome "<nome>" <pasta com os .mscx> > hinario.json` (opções em `tools/mscx2json/README.md`) e confira com `tools/validar-hinario.py`.
2. Partituras: `python3 tools/gerar-partituras.py <pasta com os .mscx> <saida> --aplicar` (MuseScore 4 e Verovio; uma versão retrato e uma paisagem por hino).

## 3. Montar os arquivos publicáveis

```sh
# hinário: o nome leva o início do SHA-256 do conteúdo
H=$(sha256sum hinario.json | cut -d' ' -f1); N=hinario-${H:0:8}.json; cp hinario.json "$N"
# partituras: o zip reproduzível de um tom (só hino-N.svg e hino-N-paisagem.svg)
python3 tools/montar-pacote.py <pasta dos SVG> partituras-<tom>-<sha8>.zip --aplicar      # o <sha8> vem do SHA-256 do zip pronto: renomeie
# sons: o pipeline está em docs/pacote-de-sons.md (baixar-sons-gm.py, preparar-sons.py)
```

## 4. Publicar o release (manual, nome novo)

Faça isto só depois de conferir os arquivos e de a PR dos fontes estar mesclada. O release é criado **à mão** por quem administra o repositório:

```sh
gh release create hinario-<sha8> hinario-<sha8>.json --repo HyakoV3/biblioteca-musical-pacotes --title "Hinário (<sha8>)" --notes "SHA-256: <sha256 completo>"
# conferir o que foi publicado, baixando de volta
curl -fsSL -o /tmp/conf.json https://github.com/HyakoV3/biblioteca-musical-pacotes/releases/download/hinario-<sha8>/hinario-<sha8>.json && sha256sum /tmp/conf.json
```

Se um release com o mesmo nome já existe, **pare**: o conteúdo mudou, então o nome (o SHA-256) mudaria; nunca troque o asset.

## 5. Atualizar o manifesto do app

1. Gere o manifesto (simula sem `--aplicar`): `python3 tools/montar-manifesto-hinario.py <URL do release>/hinario-<sha8>.json hinario-<sha8>.json --aplicar` (idem `montar-manifesto-partituras.py ... --tom <tom>` e `montar-manifesto-sons.py`).
2. Copie o conteúdo de `saida/manifesto-*.json` para `src/lib/<pacote>/manifesto.json` do **app** e abra a PR lá (o app só instala um arquivo com exatamente o tamanho e o SHA-256 do manifesto).
3. Confira contra o release: `python3 tools/verificar-manifestos.py --lib ../biblioteca-musical/src/lib --rede` (só lê). O workflow `manifestos.yml` faz o mesmo toda segunda-feira.
4. Para trocar um pacote sem APK novo: `python3 tools/montar-indice.py --lib ../biblioteca-musical/src/lib --aplicar` e publique o `indice.json` no release `indice` (ver `docs/pacote-do-hinario.md`, seção "Índice remoto").

## 6. Atualizar o pacote de exemplo do app

O app guarda só o resultado pronto. Gere `saida/exemplo/` (`python3 tools/gerar-exemplo.py --partituras --aplicar`, ver `docs/pacote-de-exemplo.md`), copie `hinario.json` e `partituras/` para `src-tauri/exemplo/` do app e abra a PR lá.

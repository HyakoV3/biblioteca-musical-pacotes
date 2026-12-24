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

## 7. Pacote extra de hinos (`natal`, `tradicionais`...)

> **A PUBLICAÇÃO exige ordem do usuário e uma versão do app que traga a função de pacotes extras** (hoje a `main` do app é 1.3.2, que **não** a tem; o `appMinimo` do item sai `1.3.3`, a próxima versão, e se a versão for outra use `--app-minimo-extras`). Sem as duas coisas, pare no passo 7.4: gerar e conferir é seguro e não publica nada.

Um pacote extra **soma** ao conteúdo do app (docs/FORMATO.md do app, "Pacotes extras de hinos"). Cada `id` tem um **bloco de 999 números, reservado e nunca reaproveitado** por outro `id`:

| `id` | nome | faixa | fontes |
|---|---|---|---|
| `tradicionais` | Hinos tradicionais | 1001 a 1999 | `fontes/tradicionais/` |
| `natal` | Natal | 2001 a 2999 | `fontes/natal/` |
| `civicos` | Hinos cívicos | 3001 a 3999 | `fontes/civicos/` |

O próximo pacote usa `4001 a 4999`, e assim por diante (`k*1000 + 1` a `k*1000 + 999`; os ids `exemplo` e `principal` são reservados).

**Hino a uma voz (pacote `civicos`).** `vozes_ly` pode ter **uma** só voz (uníssono, sem soprano/contralto/tenor/baixo): o gerador lê só essa linha, alinha a letra a ela, e o MusicXML sai só com a pauta de sol (sem pauta de fá vazia). O app já aceita hino com uma voz (sem "Só a minha voz", que exige mais de uma). O `appMinimo` do pacote `civicos` é `1.3.4` (`--app-minimo-extras 1.3.4` no `montar-indice.py`; se o índice reunir vários pacotes extras de versões diferentes, confira o `appMinimo` de cada item).

### 7.1 Regra de numeração (determinística)

Os fragmentos `fontes/<pacote>/<hino>/letras.json` guardam o número **local** (1..N, sem falta nem repetição: `tools/juntar-letras.py` confere). O arquivo `fontes/<pacote>/pacote.json` traz `faixaInicio` (o 1º número do bloco) e `licenca` (texto do pacote, até 300 caracteres); `juntar-letras.py` os põe no cabeçalho `hinario` do `letras.json` único. O gerador soma o deslocamento: o hino local `n` sai com o número `faixaInicio + n - 1` (o 3º hino de `natal` é o 2003), grava `hinario.faixa = [faixaInicio, faixaInicio + 998]` e nomeia as partituras com o número da faixa (`partituras/hino-2003.svg`). `--faixa-inicio N` no `gerar-exemplo.py` vale mais que o `pacote.json`. Como o número é a chave de gravações, favoritos e partituras no app, **nunca renumere um hino já publicado**: hino novo entra no fim (próximo local), e um removido deixa o buraco.

Hino que fica de fora até a prova chegar vai para `fontes/<pacote>/_pendentes/<hino>/` (`git mv`; o `juntar-letras.py` não lê essa pasta, a ficha continua conferida). Só antes da primeira publicação se fecha o buraco renumerando o fim da fila; depois, o número fica vago.

`pacote.json` aceita também `numerado` (opcional, booleano): `false` pede ao app que não mostre o número dos hinos do pacote; o gerador o copia para `hinario.numerado` do hinario.json (muda o hash do hinário e do item do índice). Só publique pacotes com esse campo quando o app que os lê o conhecer.

### 7.2 Créditos por hino (no fragmento)

Cada fragmento traz `creditos` (validado pelo gerador, `tools/exemplo/procedencia.py`): `letra`, `musica`, `traducao` e `edicao` (até 200 caracteres), `licenca` (até 80) e `risco` (`baixo`, `medio`, `alto`). Preencha a partir da `ficha.md`; **não invente**: dado que a ficha não traz fica ausente. Risco B da ficha vira `medio`, salvo se a ficha disser outra coisa.

### 7.3 Gerar (nada é publicado)

```sh
python3 tools/juntar-letras.py --pacote natal --aplicar        # idem tradicionais; sem --aplicar só simula
python3 tools/gerar-pacote-extra.py natal --saida /tmp/natal --aplicar
```

Isso gera `hinario.json` e os SVG (retrato e paisagem) em `/tmp/natal`, valida com `tools/validar-hinario.py`, confere que hinos e SVG estão dentro da faixa e escreve em `/tmp/natal/publicar/`: `hinario-natal-<sha8>.json`, `partituras-natal-<sha8>.zip` (reproduzível a partir dos SVG, tom Dó; os SVG levam ids do Verovio que mudam a cada geração, então **o zip muda a cada geração: publique o mesmo que você calculou, nunca regere depois**) e `natal.item.json` (o item de `pacotes[]` sem endereço, com `bytes` e `sha256` dos dois arquivos). Para conferir com o leitor real do app antes de publicar:

```sh
BM_AMOSTRA_EXTRA=/tmp/natal/hinario.json cargo test --manifest-path ../biblioteca-musical/src-tauri/Cargo.toml -- --ignored pacote_extra_real_e_aceito
```

### 7.4 Montar e conferir o índice (ainda local)

```sh
python3 tools/montar-indice.py --lib ../biblioteca-musical/src/lib \
  --pacote-extra /tmp/natal/publicar/natal.item.json --pacote-extra /tmp/tradicionais/publicar/tradicionais.item.json \
  --app-minimo-extras 1.3.3 --saida /tmp/indice.json --aplicar
python3 tools/verificar-manifestos.py --lib ../biblioteca-musical/src/lib --indice /tmp/indice.json
```

O índice junta os manifestos da `main` do app e os dois pacotes (inclua **todos** os pacotes extras publicados: o `indice.json` novo substitui o anterior). O endereço de cada pacote é o do release `<id>-<sha8 do hinário>`.

### 7.5 Publicar (SÓ com ordem do usuário e o app com a função)

1. Crie o release de cada pacote, com o hinário e as partituras (`<sha8>` = os 8 primeiros caracteres do SHA-256 do `hinario.json`; **nome novo, nunca altere o asset de um release existente**):

```sh
gh release create natal-<sha8> /tmp/natal/publicar/hinario-natal-<sha8>.json /tmp/natal/publicar/partituras-natal-<sha8z>.zip \
  --repo HyakoV3/biblioteca-musical-pacotes --title "Natal (<sha8>)" --notes "SHA-256 do hinário: <sha256 completo>"
```

2. Baixe de volta e confira com `python3 tools/verificar-manifestos.py --lib ../biblioteca-musical/src/lib --indice /tmp/indice.json --rede` (compara tamanho e SHA-256 de cada arquivo publicado).
3. Só então atualize o índice, **sem tocar nos outros assets**: `gh release upload indice /tmp/indice.json --clobber --repo HyakoV3/biblioteca-musical-pacotes`. É o único passo que muda o que os apps veem; o `indice` já existente é o único release cujo asset se troca, e o índice anterior deve ser guardado para voltar atrás.
4. Os releases `hinario-*`, `partituras-*` e os de outros pacotes **não são alterados**.

# Ficha: The First Noel, hino 5 do pacote "Hinos tradicionais"

Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-22. Não é parecer jurídico.

## Risco: B (aceito pelo responsável em 2026-12-22)

- **Provado:** a música e a letra são tradicionais anônimas (carol inglês); a edição datada de origem (*The Methodist Sunday School Hymnal*, 1911) a imprime como "Traditional" / "English Traditional". O `.ly` do Mutopia coincide **nota a nota, nas quatro vozes**, com o ABC do Open Hymnal, que declara essa edição de 1911 como fonte (soprano 73/73, tenor 68/68, baixo 69/69, contralto 59/59 notas com mesmo início e altura; ver "Conferência").
- **Não provado (o que falta):** o **harmonizador** da edição de 1911 (a página não o credita; tratado como anônimo) e a leitura do **art. 43 da Lei 9.610/98** (obra anônima: 70 anos contados de 1º/jan do ano seguinte à primeira publicação, ou seja, livre desde 1982), **pendente de advogado**. Nos EUA, obra publicada em 1911 está livre. A comparação com a página de 1911 foi **estrutural e a olho** (tom, compasso, número de estrofes e de frases, refrão, texto), não nota a nota nas quatro vozes.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `first_noel.ly` | Música (SATB, sem letra), do Mutopia Project, **sem alteração** | `9c3826496117f17e3bd1768020371a93194796ef9f12041afb54ad7e37daa923` |
| (não copiado aqui) `The_First_Noel-The_First_Noel.abc` | Conferência da música e guia do alinhamento da letra, do Open Hymnal | `777e3e5be0f1ef91f61542397709d55b80bb39ad31929ac400a3c4a2795a24d4` |
| (não copiada aqui) imagem da página de 1911 | Hino 66 (página impressa 64) | `3f1cce5b6ef2d189935d992e2f55455e7cff4f77a1288a6905cc610ceaa0aceb` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 5; `hinario.id` provisório `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fontes |
|---|---|---|---|
| Letra e melodia | **Anônimo** (carol tradicional inglês; o Mutopia dá "arr. first published 1833", e o Open Hymnal "possibly dating from as early as the 13th Century", sem prova) | não se aplica | A edição de 1911 diz "Traditional" |
| Harmonização | **Não creditada** na edição de 1911 | desconhecido | Tratada como anônima (risco B) |

Brasil: autor desconhecido, domínio público (art. 45, II, da Lei 9.610/98); a harmonização anônima de 1911 está livre desde 1982 (art. 43). EUA: publicado antes de 1931, livre. O prazo mais restritivo entre os dois é o do Brasil e já passou.

## Edição datada

*The Methodist Sunday School Hymnal*, Nova York, Methodist Book Concern, **1911**, hino 66 "The First Nowell the Angel Did Say" (música "THE FIRST NOWELL", "English Traditional"), 4 estrofes e refrão, ré maior, 3/4, 4 vozes: <https://archive.org/details/methodistsundays00meth> (folha n75, `https://archive.org/download/methodistsundays00meth/page/n75_w1400.jpg`, baixada para pasta temporária fora do repositório). É a edição que o Open Hymnal cita ("Music source: The Methodist Sunday School Hymnal, 1911 Hymn 66"). Os outros exemplares do Internet Archive da mesma obra (`methodistsundays0000john`, `methodistsundays00meth_0`) não foram abertos.

## Conferência da música (feita em 2026-12-22)

- **`.ly` x ABC, programático, voz a voz** (início e altura de cada nota, leitura do `.ly` com o leitor do próprio gerador): soprano 73/73, contralto 59/59, tenor 68/68, baixo 69/69. A única diferença é **uma nota a mais no contralto do `.ly`** (fá sustenido 4, tempo 44 em semínimas), que parece uma ligadura escrita como nota repetida; não afeta a letra (que vai no soprano). Esta conferência não prova independência: as duas digitações podem derivar do Cyber Hymnal.
- **`.ly` x página de 1911** (leitura visual da imagem): mesma armadura (2 sustenidos), 3/4, anacruse de uma semínima, frases e refrão ("Now-ell" em 4 repetições, "Born is the King of Israel", "A-men" no fim). Não conferi cada altura das 4 vozes na imagem.
- **Divergência a registrar:** o `.ly` não declara a anacruse (`\partial`); o ritmo é o da página, mas o gerador conta o primeiro tempo da anacruse como parte do compasso 1 (os compassos do `hinario.json` ficam deslocados em um tempo e o último é curto). O arquivo não foi alterado; é um defeito do Mutopia, não da edição de 1911.

## Licenças

- **Música (`first_noel.ly`)**: Mutopia Project, "The First Noel (hymntune)", digitação de Steve Dunlop, 2008-01-13 (id 1243), <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1243>, arquivo <https://www.mutopiaproject.org/ftp/Traditional/first_noel/first_noel.ly>. `copyright = "Public Domain"`; rodapé "placed in the public domain by the typesetter", <http://creativecommons.org/licenses/publicdomain>; regras em <https://www.mutopiaproject.org/legal.html>. Cobre a **digitação**; não prova a harmonização. Fonte declarada: cyberhymnal.org ("crosschecked against other sources").
- **ABC (Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/The_First_Noel/The_First_Noel-The_First_Noel.abc> (espelho; último commit do espelho `d35811b2d5c9b0bbc5887d60a2936454815416e8`, 2017-01-21). Cabeçalho: "copyright: public domain"; sem arquivo de licença no espelho; termos em <https://openhymnal.org/copying.html>. Declaração do mantenedor, sem garantia. O ABC **não está no repositório**; serviu só de guia para o alinhamento. Sem campo `S:` de livro protegido (cita a edição de 1911).

## Escolhas editoriais

- **Estrofes:** as 4 da edição de 1911 (a 5ª do ABC, "Then did they know assuredly", **não está na página de 1911** e não foi usada), cada uma com o refrão, como no ABC.
- **Texto:** o da página de 1911, com maiúsculas e "Nowell" ("Now-ell"; o ABC escreve "No-el"). Diferenças do ABC: "keeping their sheep" na estrofe 1 (o ABC traz "tending"), "wise men" em minúsculas, "O'er" na estrofe 4 (o ABC traz "Ov-er", duas sílabas em duas notas; aqui "O'er" na primeira e `_` na segunda: **decisão editorial**).
- **Alinhamento:** 73 notas do soprano, todas conferidas contra a contagem de marcas por estrofe (o gerador confere). Melismas com `_`.
- **Tom e andamento:** ré maior, sem transposição; andamento 107, o do `.mid` do Mutopia (o ABC marca 100).
- **Títulos:** `titulo` é o original "The First Noel" (grafia do Mutopia e do ABC; a página de 1911 diz "The First Nowell"); `titulos` pt "O primeiro Natal" e es "El primer Noel" são tradução descritiva do título feita para este pacote (a chave `en` falta de propósito, pela regra do gerador). Nenhuma tradução da letra.

## Como gerar (só para conferir)

```sh
python3 tools/gerar-exemplo.py --fontes fontes/tradicionais --saida <pasta fora do repositório> --id tradicionais --nome "Hinos tradicionais" --aplicar
```

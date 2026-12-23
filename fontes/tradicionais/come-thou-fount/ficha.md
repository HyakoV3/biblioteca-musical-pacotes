# Ficha: Come, Thou Fount of Every Blessing (Nettleton), hino 5 do pacote "Hinos tradicionais"

Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-23. Não é parecer jurídico. **Em inglês.**

## Risco: B (aceito pelo responsável em 2026-12-22)

- **Provado:** letra de Robert Robinson (óbito 1790) e melodia publicada em 1813 por John Wyeth (óbito 1858; a edição de 1921 a atribui a Asahel Nettleton, óbito 1844), com óbitos em duas fontes (abaixo): livres no Brasil e nos EUA. A edição datada (*The Evangelical Hymnal*, 1921, hino 256) é uma página **sem aviso de copyright**, legível, com três estrofes e a harmonização em quatro vozes, e é a fonte que o ABC cita; o ABC coincide **100%** com a transcrição.
- **Não provado (o que falta):** quem harmonizou as quatro vozes (não creditado na página) e a conferência nota a nota das vozes internas contra a página (só a estrutura e a melodia foram conferidas por contorno). Se for anônima de 1921, vale o art. 43 da Lei 9.610/98 (70 anos da publicação, livre desde 1992) e os EUA (publicado antes de 1931), pendente de advogado.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `come-thou-fount.ly` | **Transcrição própria** do projeto (mi bemol maior, 3/4, SATB, sem letra), feita por conversão programática do ABC do Open Hymnal e conferida (estrutura e melodia) contra a página de 1921; **não é cópia de nenhuma edição digital** | `9b594c7ebc6b8eeb624c5c986dd0a5ce403fccd23552b45699fd315aebf04238` |
| (não copiado aqui) `Come_Thou_Fount-Nettleton.abc` | Origem das notas e do alinhamento, do Open Hymnal | `3dd28cd1f38563c4c7de02d0d81aac05e2f9f93b37a3d9f2c21c97b617937be7` |
| (não copiado aqui) `nettleton.ly` do Mutopia ("Netteton") | Só comparação, **não usado** | `50037b9400499b3ce16a4a0dd5dddbf8daf0005af4c4bd23323299ed6b544814` |
| (não copiada aqui) imagem da página de 1921 | `https://archive.org/download/evangelicalhymna00evan/page/n218_w1600.jpg` | `dd3abe0d1141a6c955a9b6f6f1209eee77531861c894e02a7ef6137a3b69ebac` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 5; `hinario.id` `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1758) | Robert Robinson | 27/09/1735 / 09/06/1790 | Wikipédia (en) <https://en.wikipedia.org/wiki/Robert_Robinson_(Baptist)> | Wikidata Q3938410 <https://www.wikidata.org/wiki/Q3938410>; Open Hymnal ("1735-1790") |
| Melodia "Nettleton" (1813) | John Wyeth (editor da *Repository of Sacred Music*) | 31/03/1770 / 23/01/1858 | Wikipédia (en) <https://en.wikipedia.org/wiki/John_Wyeth> | Mutopia, cabeçalho de `nettleton.ly` ("John Wyeth (1770-1858), 1813") |
| Melodia, autoria atribuída | Asahel Nettleton | 21/04/1783 / 16/05/1844 | Wikipédia (en) <https://en.wikipedia.org/wiki/Asahel_Nettleton> | Wikidata Q720412 <https://www.wikidata.org/wiki/Q720412>; a página de 1921 e o Open Hymnal ("Nettleton, 1812") |
| Harmonização das 4 vozes | não creditada na página | | | O ABC diz "arranger: unknown" |

Brasil: Robinson (1790), Wyeth (1858) e Nettleton (1844) livres há muito tempo; EUA: publicado até 1930 é livre. A atribuição da melodia (a Wyeth, que a publicou, ou a Nettleton) não altera o resultado.

## Edição datada (conferência de 2026-12-23)

*The Evangelical Hymnal*, Cleveland, Board of Publication of the Evangelical Church, **1921** (o Internet Archive marca "NOT_IN_COPYRIGHT"): <https://archive.org/details/evangelicalhymna00evan> (imagem n218, página impressa 189; hino **256**, "NETTLETON 8787 D", Robert Robinson, 1758, Ashael Nettleton, 1812; 3 estrofes; sem aviso de copyright na página). O ABC cita "The Evangelical Hymnal, 1921, Hymn 256 (quase igual ao *Presbyterian Hymnal*, 1874, hino 94)"; o hino 179 da mesma edição usa a mesma melodia com outra letra.

Leitura visual da página: três bemóis (mi bemol maior), 3/4, anacruse de duas colcheias, 16 compassos, quatro vozes, a mesma letra das 3 estrofes. O contorno do soprano coincide com o ABC. **Não foi conferida nota a nota.**

**Conferência programática:** a transcrição `.ly` relida com o leitor do gerador coincide **100%** com o ABC (soprano 63, alto 60, tenor 61, baixo 61 notas).

**Mutopia x ABC (não usado):** o `nettleton.ly` está um semitom abaixo (ré maior). O **soprano é idêntico** (63/63); alto 57/60, tenor 51/61 e baixo 47/61: as vozes internas e o baixo **diferem** em vários compassos, o que mostra outra harmonização; a página só foi confrontada com o ABC.

## Licenças

- **Transcrição (`come-thou-fount.ly`)**: licença do projeto, como obra derivada de obra livre.
- **ABC (Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/Come_Thou_Fount/Come_Thou_Fount-Nettleton.abc> (espelho, commit `d35811b2d5c9b0bbc5887d60a2936454815416e8`, 2017-01-21); "copyright: public domain"; sem arquivo de licença no espelho; termos em <https://openhymnal.org/copying.html>. Declaração do mantenedor, sem garantia; **não está no repositório**.
- **Mutopia `nettleton.ly`**: "Public Domain" (digitador Steve Dunlop, 2008-02-19), <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1282>. Só comparação; **não copiado nem usado**.

## Escolhas editoriais

- **Estrofes: 3** (as da página de 1921); as outras duas do ABC ("Sorrowing I shall be in spirit", "O that day when freed from sinning") **não estão na página** e ficaram de fora. O texto é o da página (a ordem das estrofes da página, 1, "Here I raise mine Ebenezer", 2, difere da do ABC).
- **Alinhamento:** 63 marcas por estrofe. O ABC alinha as estrofes às "casas" melódicas: na 3ª frase há ornamentos de semicolcheias (melismas). A estrofe 1 é a do ABC; as estrofes 2 e 3 usam as casas do ABC com o texto da página (a 3ª frase da estrofe 3, "Prone to wander", é a do ABC; a da estrofe 2, "Jesus sought me", **foi alinhada por mim**, com os melismas "Je- sus _" e "stran- _ ger", "Wand'- ring _"). O gerador conferiu a conta de cada estrofe.
- **Tom e andamento:** mi bemol maior, 3/4; andamento **90** (o do ABC; o Mutopia não tem). O "Amen" final da página não foi transcrito.
- **Títulos:** original "Come, Thou Fount of Every Blessing"; `titulos` pt e es são tradução descritiva feita para este pacote. Nenhuma tradução da letra.

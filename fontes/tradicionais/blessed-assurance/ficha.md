# Ficha: Blessed Assurance (Assurance), hino 4 do pacote "Hinos tradicionais"

Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-23. Não é parecer jurídico. **Em inglês.**

## Risco: B (aceito pelo responsável em 2026-12-22)

- **Provado:** letra de Fanny J. Crosby (óbito 1915) e música de Phoebe P. Knapp (óbito 1908), ambas de 1873, com óbito em duas fontes (abaixo): livres no Brasil (vida + 70 anos: 1985 e 1979) e nos EUA (publicado em 1873). O `.ly` do Mutopia e o ABC do Open Hymnal têm **as mesmas quatro vozes** (73 notas em cada voz, 100% de coincidência de início e altura), e o ABC cita uma edição datada de 1875 em que a música é creditada a "Mrs. Joseph F. Knapp".
- **Não provado (o que falta):** a conferência **nota a nota** das quatro vozes contra a página de 1875 (a página escreve em 3/4 com tercinas, o `.ly` em 9/8, o que dificulta a leitura; conferida só a estrutura). Por isso B e não A.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `blessed_assurance.ly` | Música (SATB, sem letra), do Mutopia Project, **sem alteração** | `828a8b28112acd4f2dc2a0f8e1b98355d0d578e47c6316e5a43725a756d17038` |
| (não copiado aqui) `Blessed_Assurance-Blessed_Assurance-Assurance.abc` | Letra e conferência da música, do Open Hymnal | `595a78d4fd92e3663e35060242770bac94626924a1c77af4c2d36c4cdb426f89` |
| (não copiada aqui) imagem da página de 1875 | `https://archive.org/download/lesserhymnalcoll0000vari/page/n239_w1600.jpg` | `0220e8d6d20f3960866512f775f5cdf620bad0ed841af9bef882069a08395c84` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 4; `hinario.id` `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1873) | Fanny Jane Crosby (Van Alstyne) | 24/03/1820 / 12/02/1915 | Wikipédia (en) <https://en.wikipedia.org/wiki/Fanny_Crosby> | Wikidata Q257456 <https://www.wikidata.org/wiki/Q257456>; Open Hymnal ("1820-1915") |
| Música "Assurance" (1873) | Phoebe Palmer Knapp | 09/03/1839 / 10/07/1908 | Wikipédia (en) <https://en.wikipedia.org/wiki/Phoebe_Knapp> | Wikidata Q7186678 <https://www.wikidata.org/wiki/Q7186678>; Mutopia, cabeçalho de `blessed_assurance.ly` ("Phoebe P. Knapp (1839-1908)") |
| Harmonização das 4 vozes | A edição de 1875 diz "Music by Mrs. Joseph F. Knapp, by per[mission]"; o ABC diz "attr. to Mrs. Joseph Knapp" | | | |

Brasil: vida + 70 anos (Lei 9.610/98, art. 41): Crosby (1915) livre desde 1986; Knapp (1908) livre desde 1979. EUA: publicado até 1930 é livre. Nenhum co-autor vivo depois de 1955 aparece nas fontes abertas.

## Edição datada (conferência de 2026-12-23)

*The Lesser Hymnal: a collection of hymns selected chiefly from the Standard Hymn-Book of the Methodist Episcopal Church*, Nova York, Nelson & Phillips, **1875**: <https://archive.org/details/lesserhymnalcoll0000vari> (imagem n239, página impressa 234; hino **323**, "BLESSED ASSURANCE. T. P. 150. Music by Mrs. Joseph F. Knapp, by per."; 3 estrofes e o coro). O ABC cita "The Lesser Hymnal, 1875 hymn 323" (a mesma).

Leitura visual da página: dois sustenidos na armadura (ré maior), quatro sistemas (as 3 estrofes e o coro), mesma estrutura de frases e **a mesma letra das três estrofes** (a edição escreve "Saviour"; o ABC, "Savior"). A página é notada em 3/4 com tercinas e o `.ly` em 9/8 (mesma duração por compasso). **Não foi conferida nota a nota.**

**Conferência programática `.ly` x ABC:** soprano, alto, tenor e baixo, 73 notas cada, **todas coincidem** em início e altura.

## Licenças

- **Música (`blessed_assurance.ly`)**: Mutopia Project, "Blessed Assurance (hymntune)", digitação de Steve Dunlop (2008, fonte declarada www.cyberhymnal.org), <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1225>, arquivo <https://www.mutopiaproject.org/ftp/KnappPP/blessed_assurance/blessed_assurance.ly>. Licença: "Public Domain" (`copyright = "Public Domain"`; rodapé "placed in the public domain by the typesetter"); regras em <https://www.mutopiaproject.org/legal.html>. A dedicação cobre a **digitação**.
- **Letra (`.abc` do Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/Blessed_Assurance/Blessed_Assurance-Blessed_Assurance-Assurance.abc> (espelho, commit `d35811b2d5c9b0bbc5887d60a2936454815416e8`, 2017-01-21); "copyright: public domain"; sem arquivo de licença no espelho; termos em <https://openhymnal.org/copying.html>. Declaração do mantenedor, sem garantia.

## Escolhas editoriais

- **Estrofes: 3** (as da edição de 1875) e o coro, que se repete em cada estrofe. Letra do ABC, alinhada nota a nota (73 marcas por estrofe, sem melismas). Correções do ABC: "pur- chase of God" virou "pur- chased of God" (como na página); "Bless- èd a- ssu- rance" virou "Bless- ed as- sur- ance"; a divisão das sílabas de "story" e "whispers" segue a pronúncia.
- **Divergência de texto:** o ABC (e a letra original de 1873) trazem "Visions of rapture **now** burst on my sight"; a página de 1875 escreve "Visions of rapture burst on my sight", sem "now". Mantive o "now", porque é ele que o ABC alinhou à nota; não conferi a letra de 1873 numa edição própria.
- **Tom e andamento:** ré maior, 9/8, anacruse de 3 colcheias; andamento **100** (o do ABC; o `.ly` não tem andamento).
- **Títulos:** original "Blessed Assurance"; `titulos` pt e es são tradução descritiva do título feita para este pacote. Nenhuma tradução da letra.

## O que falta provar

Conferir nota a nota as quatro vozes contra a página de 1875 (e achar a primeira publicação, de 1873, que não foi localizada); só então o hino sobe para A.

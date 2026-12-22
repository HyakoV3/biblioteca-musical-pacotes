# Ficha: O Little Town of Bethlehem (St. Louis), hino 6 do pacote "Hinos tradicionais"

Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-22. Não é parecer jurídico.

## Risco: B (aceito pelo responsável em 2026-12-22)

- **Provado:** letra e melodia têm autores com óbito conferido em duas fontes cada (abaixo), há mais de 70 anos; a melodia do `.ly` (soprano) coincide com a da edição datada de 1898 e com o ABC (56 de 57 notas; a diferença é de ritmo).
- **Não provado (o que falta):** a **harmonização** em quatro vozes do `.ly` não tem arranjador nem edição datada provados: a página de 1898 credita só "Lewis H. Redner, 1868" (que pode ser o próprio harmonizador, o que não está provado). A comparação com a página foi **a olho**, não nota a nota (ver "Conferência"). O Mutopia cita o cyberhymnal.org.
- **Arranjo do ABC NÃO usado:** o ABC do Open Hymnal traz `S: Music source: 'Lutheran Worship' Hymnal, 1982 Hymn 60` (livro **protegido**) e também `The Chapel Hymnal, 1898, Hymn 76, slightly altered`. Por causa do primeiro, **a harmonização do ABC não foi usada** (e o `.ly` difere dela nas vozes de baixo, ver abaixo). Do ABC veio só o alinhamento letra x nota do soprano (a melodia é a mesma), conferido contra o texto da página de 1898.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `st_louis.ly` | Música (SATB, sem letra), do Mutopia Project, **sem alteração** | `302611825c0733e76a878e8b1b4960b850ba3c21542c1fe4ba2a002160ee0d68` |
| (não copiado aqui) `O_Little_Town_Of_Bethlehem-St_Louis.abc` | Só comparação e guia do alinhamento da letra, do Open Hymnal | `e1fb52c79a36ad34b405131949118e69fa26147ec2ffe519617b8f6925b35be9` |
| (não copiada aqui) imagem da página de 1898 | Hino 76 | `bfabf337b95dd7378c6df7658e351eb75eaf409c6192259398fba247810e6ff2` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 6; `hinario.id` provisório `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1867/1868) | Phillips Brooks | 13/12/1835 / 23/01/1893 | Wikidata Q974734 <https://www.wikidata.org/wiki/Q974734> (referências SNAC, IMSLP, Find a Grave, BnF) | Wikipédia (en) <https://en.wikipedia.org/wiki/Phillips_Brooks> |
| Música "St. Louis" (1868) | Lewis Henry Redner | 15/12/1831 / 29/08/1908 | Wikidata Q4392214 <https://www.wikidata.org/wiki/Q4392214> (SNAC, IMSLP, Find a Grave) | Wikipédia (en) <https://en.wikipedia.org/wiki/Lewis_Redner>. O Mutopia e o ABC escrevem "1830-1908" (o nascimento diverge em um ano; o óbito não) |

Brasil: vida + 70 anos (Lei 9.610/98, art. 41): Brooks (1893) e Redner (1908) livres desde 1º/jan/1964 e 1979. EUA: publicado até 1930, livre. O mais restritivo (Brasil, óbito de Redner) já passou. A harmonização não creditada em 1898 é tratada como anônima (art. 43: 70 anos da primeira publicação, livre desde 1969).

## Edição datada

*The Chapel Hymnal*, Filadélfia, Presbyterian Board of Publication and Sabbath-School Work, **1898**, hino 76 "ST. LOUIS 8.6.8.6.7.6.8.6." (seção "The Nativity"), 4 estrofes, fá maior, 4/4, 4 vozes, "Lewis H. Redner, 1868", letra "Bishop Phillips Brooks, 1868": <https://archive.org/details/chap98bens> (folha n80, `https://archive.org/download/chap98bens/page/n80_w1400.jpg`, baixada para pasta temporária fora do repositório). Outros exemplares (`chapelhymnaltch00bens`, `chapelhymnal0000unse_a9j9`) não foram abertos.

## Conferência da música (feita em 2026-12-22)

- **`.ly` x ABC, programático, voz a voz:** soprano 56/57 notas com mesmo início e altura (a nota do tempo 28,5 do `.ly` cai em 28 no ABC: o `.ly` traz semínima pontuada e colcheia "lá-sol" no compasso 8, onde o ABC traz duas semínimas); contralto 51/56, tenor 49/58, baixo 47/55. As diferenças das vozes de baixo estão nos compassos 11 a 13 (ABC: harmonização do *Lutheran Worship* 1982 com "slightly altered" da de 1898; `.ly`: outra, de fonte do Cyber Hymnal) e em uma oitava do baixo no compasso 4. **Como o `.ly` não segue o ABC, não herda a suspeita do arranjo de 1982** (mas também não está provado contra a de 1898).
- **`.ly` x página de 1898 (leitura visual):** mesma armadura (um sustenido), 4/4, anacruse de uma semínima, 4 frases de 4 compassos, "A-men" final; o ritmo pontuado do último compasso ("Are met in thee to-night") confere; os acidentes (sol sustenido e bequadros) aparecem nos compassos esperados. **Não conferi cada altura das 4 vozes**, e o compasso 8 ficou inconclusivo.

## Licenças

- **Música (`st_louis.ly`)**: Mutopia Project, "St. Louis (hymntune)", digitação de Steve Dunlop, 2008-02-19 (id 1292), <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1292>, arquivo <https://www.mutopiaproject.org/ftp/RednerLH/st_louis/st_louis.ly>. `copyright = "Public Domain"`; rodapé "placed in the public domain by the typesetter", <http://creativecommons.org/licenses/publicdomain>; regras em <https://www.mutopiaproject.org/legal.html>. Cobre a **digitação**; não prova a harmonização.
- **ABC (Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/O_Little_Town_Of_Bethlehem/O_Little_Town_Of_Bethlehem-St_Louis.abc> (espelho, commit `d35811b2d5c9b0bbc5887d60a2936454815416e8`); "copyright: public domain", sem arquivo de licença, termos em <https://openhymnal.org/copying.html>. **Não está no repositório e a harmonização dele não foi usada** (campo `S:` cita o *Lutheran Worship*, 1982).

## Escolhas editoriais

- **Estrofes:** as 4 da página de 1898 (a estrofe "Where children pure and happy" do poema original, que está no ABC, **não está na página**; o ABC a numera 4, e a 5ª do ABC é a 4ª aqui). Texto da página, com "given" e "heaven" por extenso (o ABC traz "giv'n" e "Heav'n"; cada um cai em uma nota). "Wond'ring" mantido.
- **Alinhamento:** 57 notas do soprano, uma marca por nota; melismas com `_`; conferido por contagem em cada estrofe (o gerador confere). A divisão em sílabas vem do ABC e foi conferida contra o texto da página.
- **Tom e andamento:** fá maior, sem transposição; andamento 110, o do `.mid` do Mutopia (o ABC marca 100).
- **Títulos:** `titulo` é o original "O Little Town of Bethlehem"; `titulos` pt "Ó pequena cidade de Belém" e es "Oh pequeña ciudad de Belén" são tradução descritiva do título feita para este pacote. Nenhuma tradução da letra.

## Como gerar (só para conferir)

```sh
python3 tools/gerar-exemplo.py --fontes fontes/tradicionais --saida <pasta fora do repositório> --id tradicionais --nome "Hinos tradicionais" --aplicar
```

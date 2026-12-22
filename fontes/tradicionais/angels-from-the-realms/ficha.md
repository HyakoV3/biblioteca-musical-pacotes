# Angels, From the Realms of Glory (Regent Square): ficha de procedência e risco

Hino número 10 do pacote "Hinos tradicionais" (id provisório `tradicionais`), em **inglês**. Pasta própria para poder remover ou separar a obra depois. Pesquisa de 2026-12-22. Não é parecer jurídico.

**RISCO: B (aceito pelo usuário em 2026-12-22).** Letra de Montgomery (m. 1854) e música de Smart (m. 1879) estão livres; a edição datada de origem (1867) **não foi aberta** e as duas digitações (Mutopia e Open Hymnal) podem derivar da mesma fonte.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `regent_square.ly` | Música (SATB, sem letra), do Mutopia Project, **sem alteração** | `87554f56f869878415a550582d47d8e5686dadcc4b52c4e2eb20708b094c6bbe` |
| (não copiado aqui) `Angels_From_The_Realms_Of_Glory-Regent_Square.abc` | Letra e conferência da música, do Open Hymnal | `fec79e236ed1cf0c2e91608f07af43626708b5edc3acdf5a2d2cc1185ac32fa2` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 10; `hinario.id` provisório `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1816) | James Montgomery | 04/11/1771 / 30/04/1854 | Wikidata Q3269483 <https://www.wikidata.org/wiki/Q3269483> | Wikipedia <https://en.wikipedia.org/wiki/James_Montgomery_(poet)> (Open Hymnal: 1771-1854) |
| Música "Regent Square" (1866/1867) e harmonização | Henry Thomas Smart | 1813 / 1879 | Wikidata Q466189 <https://www.wikidata.org/wiki/Q466189> ("English organist and composer (1813-1879)") | Mutopia, cabeçalho do `.ly` ("1813-1879", 1867); Open Hymnal (mesma data). Não achei uma segunda fonte independente em hinário |
| Harmonização das 4 vozes | atribuída a Smart (o ABC diz "arranger: unknown", citando a edição de 1867) | | | A página de 1920 abaixo escreve "Henry Smart, 1866" para a tune |

Brasil: vida + 70 anos (Lei 9.610/98, art. 41); EUA: publicado até 1930 é livre. Regra do prazo mais restritivo: Montgomery (1854) e Smart (1879) estão livres nos dois países; as publicações (1816, 1866/67, 1920) são anteriores a 1931.

## Edição datada

- **Edição citada pelo ABC e pelo Mutopia (1867), não aberta:** *Psalms and Hymns for Divine Worship*, Presbyterian Church of England, 1867 (edição com música); a de 1866 que achei no Internet Archive (<https://archive.org/details/fordi00pres>) é só de palavras.
- **Edição aberta como conferência parcial:** *The Hymnal of the Reformed Church*, Filadélfia, **1920**, hino 236 "Regent Square 8.7.8.7.8.7., Henry Smart, 1866" (outra letra, a mesma melodia; imagem na página 369 do PDF do item <https://archive.org/details/bwb_T3-CBR-617>). Leitura visual: si bemol maior, 4/4, e o soprano dos dois primeiros compassos (fá, ré, si bemol, fá | ré pontuado...) coincidem com o `.ly`. Não foi conferido nota a nota, e a harmonização de 1920 é dessa edição, não a de 1867.

## Comparação do `.ly` com a edição datada e com o ABC (conferência feita em 2026-12-22)

Método: o `.ly` foi lido com o próprio leitor do gerador (`tools/exemplo/lilypond.py`) e o ABC com um leitor à parte; as quatro vozes foram comparadas voz a voz, por início e altura de cada nota (ligaduras unidas). Os arquivos baixados ficaram fora do repositório e nenhum código baixado foi executado.

- O `.ly` está em **si bemol maior** e o ABC em **dó maior**: com o `.ly` subido um tom, soprano, tenor e baixo coincidem em **todas** as notas (46, 47 e 47) e o alto em 47 de 48. A única diferença é uma figura pontuada no fim do alto (a nota final do 3º compasso da última frase: no ABC `A3/2 G/`, no `.ly` duas semínimas).
- Isto mostra que as duas digitações são a **mesma harmonização**; a independência delas não está provada (ambas podem derivar do Cyber Hymnal).
- O `.ly` **não foi alterado**.

## Licenças

- **Música (`regent_square.ly`)**: Mutopia Project, digitação de Steve Dunlop (2008, fonte declarada www.cyberhymnal.org). Licença: "Public Domain" (`copyright = "Public Domain"`; rodapé "placed in the public domain by the typesetter", <http://creativecommons.org/licenses/publicdomain>); regras do Mutopia em <https://www.mutopiaproject.org/legal.html>. A dedicação cobre a **digitação**; não prova sozinha quem harmonizou as quatro vozes. Página da peça: <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1288>; arquivo: <https://www.mutopiaproject.org/ftp/SmartHT/regent_square/regent_square.ly>.
- **Letra (`.abc` do Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/Angels_From_The_Realms_Of_Glory/Angels_From_The_Realms_Of_Glory-Regent_Square.abc>. Cabeçalho: "copyright: public domain"; fonte da música "Psalms and Hymns for Divine Worship, 1867 Hymn 58". O repositório espelho (mzealey/openhymnal, último commit 2017-01-21, `d35811b2d5c9b0bbc5887d60a2936454815416e8`) não tem arquivo de licença; o domínio público é declaração do mantenedor, sem garantia. Termos do projeto: <https://openhymnal.org/copying.html>. O texto em si está livre pelo óbito dos autores (acima).

## Escolhas editoriais

- **Estrofes: 5** (as 5 alinhadas do ABC; as estrofes 6 e 7 do ABC ("Though an Infant now we view Him", "All creation, join in praising") ficaram de fora porque o ABC não as alinha), cada uma com o coro "Come and worship" repetido (como o ABC o escreve no fim). A letra é a do ABC; "Messiah's" e "the infant" ocupam duas notas cada (`_`).
- **Tom e andamento:** si bemol maior, 4/4; andamento 117 (o do MIDI do Mutopia; o ABC marca 100).
- **Títulos:** original "Angels, From the Realms of Glory"; `titulos` pt e es são tradução descritiva do título, feita para este pacote.

## O que falta provar

Abrir a edição de 1867 (com música) e conferir as quatro vozes; achar uma segunda fonte independente para o óbito de Smart (1879); decidir se as estrofes 6 e 7 entram.

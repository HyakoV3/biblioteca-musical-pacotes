# Away in a Manger (Mueller): ficha de procedência e risco

Hino número 11 do pacote "Hinos tradicionais" (id provisório `tradicionais`), em **inglês**. Pasta própria para poder remover ou separar a obra depois. Pesquisa de 2026-12-22. Não é parecer jurídico.

**RISCO: B (aceito pelo usuário em 2026-12-22).** Música de Murray (m. 1905) e letra anônima de 1885 estão livres, mas as vozes inferiores do `.ly` **não coincidem** com as da edição datada de 1919 (nem com o ABC que a segue): a harmonização do `.ly` não tem fonte provada.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `mueller.ly` | Música (SATB, sem letra), do Mutopia Project, **sem alteração** | `452892017f5b9487375d28787e1caafba190928191563c7a9d42ab1d4ba83f65` |
| (não copiado aqui) `Away_In_A_Manger-Mueller.abc` | Letra e conferência da música, do Open Hymnal | `e356f247be9906f6c158ba5a872e9592eaf1972ddc37725cb7716db40046c691` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 11; `hinario.id` provisório `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra, estrofes 1 e 2 (1885) | anônima (publicada na Filadélfia em 1885, segundo o ABC); **não é de Martinho Lutero** (atribuição errada comum) e a 3ª estrofe é de outro autor (ver abaixo) | | Open Hymnal (cabeçalho do ABC: "stanzas 1,2 anonymous published Philadelphia, 1885") | Edição de 1919 abaixo (a página não traz autor das estrofes 1 e 2) |
| Letra, 3ª estrofe | John Thomas McFarland (segundo o ABC: 1851-1913) | 1851 / 1913 | Open Hymnal (OHAUTHOR) | **não verificada com 2 fontes**: a estrofe **não foi usada** |
| Música "Mueller" (1887) | James Ramsey Murray | 07/03/1841 / 10/03/1905 | Wikidata Q5998000 <https://www.wikidata.org/wiki/Q5998000> | Wikipedia <https://en.wikipedia.org/wiki/James_Ramsey_Murray> ("1841-1905"); Mutopia no `.ly` |
| Outra melodia (não usada) | William J. Kirkpatrick, "Cradle Song" (1895; m. 1921) | | | **Não é esta**: "Mueller" é a de Murray; o Mutopia e o ABC usam a de Murray. Kirkpatrick (m. 1921) está livre no Brasil desde 1992, mas essa melodia fica fora do pacote |

Brasil: vida + 70 anos (Lei 9.610/98, art. 41); EUA: publicado até 1930 é livre. Regra do prazo mais restritivo: Murray (1905): livre. Letra anônima de 1885: no Brasil, obra anônima 70 anos após a publicação (1955), livre; nos EUA, publicada antes de 1931. As melodias e atribuições de outros compositores (Kirkpatrick) não foram usadas.

## Edição datada

- **Edição aberta:** *Hymnal for American Youth*, ed. H. Augustine Smith, Nova York, The Century Co., **1919**, hino 84 "Away in a Manger" (Nativity), páginas 70-71 (imagens `n95` e `n96`): <https://archive.org/details/hymnalforameri00smit>; a imagem da 2ª metade (`https://archive.org/download/hymnalforameri00smit/page/n96_w1600.jpg`) foi lida; a 1ª metade (`n95`, com o cabeçalho e o crédito) **não foi aberta**.
- **Resultado:** a página de 1919 escreve o acompanhamento em **acordes de bloco** (mínima pontuada por compasso no baixo), como o ABC; o `.ly` tem tenor e baixo em movimento de semínimas. Logo as vozes inferiores do `.ly` são **outra harmonização** que não a de 1919. O texto de 1919 da 2ª estrofe termina "And stay by my side Until morning is nigh" (o ABC escreve "cradle til").
- A música de Murray saiu antes, em *Dainty Songs for Little Lads and Lasses*, Cincinnati, 1887 (citada pelo ABC; não aberta).

## Comparação do `.ly` com a edição datada e com o ABC (conferência feita em 2026-12-22)

Método: o `.ly` foi lido com o próprio leitor do gerador (`tools/exemplo/lilypond.py`) e o ABC com um leitor à parte; as quatro vozes foram comparadas voz a voz, por início e altura de cada nota (ligaduras unidas). Os arquivos baixados ficaram fora do repositório e nenhum código baixado foi executado.

- **Soprano:** 42 de 44 notas coincidem com o ABC em início e altura; a sequência de alturas é idêntica. As 2 notas que diferem (duas ocorrências) são o ritmo pontuado: o ABC e a página de 1919 escrevem `A3/2 G/` (semínima pontuada e colcheia) onde o `.ly` escreve duas semínimas.
- **Alto:** 36 de 44 coincidem. **Tenor e baixo:** só 7 e 6 coincidem; o ABC (e a página de 1919) têm um acorde por compasso embaixo, o `.ly` tem a harmonia em movimento. O `.ly` é, portanto, uma harmonização diferente da datada.
- O `.ly` escreve `\time 4/4` mas a música é em 3/4 com anacruse de uma semínima; o gerador lê assim mesmo e a letra acende no ritmo certo da melodia (conferido). O `.ly` **não foi alterado**.

## Licenças

- **Música (`mueller.ly`)**: Mutopia Project, digitação de Steve Dunlop (2008, fonte declarada www.cyberhymnal.org). Licença: "Public Domain" (`copyright = "Public Domain"`; rodapé "placed in the public domain by the typesetter", <http://creativecommons.org/licenses/publicdomain>); regras do Mutopia em <https://www.mutopiaproject.org/legal.html>. A dedicação cobre a **digitação**; não prova sozinha quem harmonizou as quatro vozes. Página da peça: <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1264>; arquivo: <https://www.mutopiaproject.org/ftp/MurrayJR/mueller/mueller.ly>.
- **Letra (`.abc` do Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/Away_In_A_Manger/Away_In_A_Manger-Mueller.abc>. Cabeçalho: "copyright: public domain"; fonte da música "Hymnal for American Youth, 1919, hino 84 (ed. H. Augustine Smith)". O repositório espelho (mzealey/openhymnal, último commit 2017-01-21, `d35811b2d5c9b0bbc5887d60a2936454815416e8`) não tem arquivo de licença; o domínio público é declaração do mantenedor, sem garantia. Termos do projeto: <https://openhymnal.org/copying.html>. O texto em si está livre pelo óbito dos autores (acima).

## Escolhas editoriais

- **Estrofes: 2** (1 e 2, as de 1885, anônimas; a 3ª, atribuída a McFarland, ficou fora por falta de 2 fontes; a página de 1919 traz só duas). 4 versos por estrofe, alinhados às 44 notas do soprano ("sky" tem 2 notas na 1ª estrofe).
- **Texto:** o da 1ª estrofe é o do ABC; o da 2ª estrofe, no último verso, segue a página de 1919 ("And stay by my side Until morning is nigh"), não o ABC.
- **Andamento:** 115 (o do MIDI do Mutopia; o ABC marca 100).
- **Títulos:** original "Away in a Manger"; `titulos` pt e es são tradução descritiva do título, feita para este pacote. A grafia "Mueller" é só o nome da melodia.

## O que falta provar

Abrir a página `n95` de 1919 (crédito do arranjador) e achar uma edição com a harmonização do `.ly` (por exemplo a de *Dainty Songs*, 1887, ou outra anterior a 1931), ou trocar a harmonização pela de 1919 (acordes de bloco) em um `.ly` derivado e registrado; confirmar a autoria da 3ª estrofe se um dia ela entrar.

# It Came Upon the Midnight Clear (Carol): ficha de procedência e risco

Hino número 9 do pacote "Hinos tradicionais" (id provisório `tradicionais`), em **inglês**. Pasta própria para poder remover ou separar a obra depois. Pesquisa de 2026-12-22. Não é parecer jurídico.

**RISCO: B (aceito pelo usuário em 2026-12-22).** Letra de Sears (m. 1876) e música de Willis (m. 1900) estão livres; a harmonização em quatro vozes do `.ly` não tem autor creditado e a edição datada abaixo só foi conferida em parte.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `carol.ly` | Música (SATB, sem letra), do Mutopia Project, **sem alteração** | `721e2c5bf7efe5cd0038c5ad6e62bcf591be2af910c74d5aa2b2e672c7f256ed` |
| (não copiado aqui) `It_Came_Upon_A_Midnight_Clear-Carol.abc` | Letra e conferência da música, do Open Hymnal | `96d412a50fb498174c0dc601fea81f1410022097780dd6808d08a9898a10f315` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 9; `hinario.id` provisório `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1849) | Edmund Hamilton Sears | 06/04/1810 / 14/01/1876 | Wikidata Q5339812 <https://www.wikidata.org/wiki/Q5339812> | Wikipedia <https://en.wikipedia.org/wiki/Edmund_Sears> (Open Hymnal: 1810-1876) |
| Música "Carol" (1850) | Richard Storrs Willis | 10/02/1819 / 07/05/1900 | Wikidata Q3431242 <https://www.wikidata.org/wiki/Q3431242> | Wikipedia <https://en.wikipedia.org/wiki/Richard_Storrs_Willis>; Mutopia no cabeçalho do `.ly` ("1819-1900", 1850) |
| Harmonização das 4 vozes | não creditada | | | O ABC diz "arranger: unknown"; ver "Edição datada" |

Brasil: vida + 70 anos (Lei 9.610/98, art. 41); EUA: publicado até 1930 é livre. Regra do prazo mais restritivo: Sears (1876) e Willis (1900) estão livres nos dois países; as datas de publicação (1849, 1850, 1866, 1920) são anteriores a 1931. Nenhum co-autor vivo depois de 1955 aparece nas fontes abertas. A harmonização é o ponto aberto (risco B).

## Edição datada

- **Edição aberta:** *The Hymnal of the Reformed Church*, Filadélfia, Publication and Sunday School Board of the Reformed Church in the United States, **1920** (copyright 1920 General Synod of the Reformed Church in the United States and in America), hino 122, "Carol C.M.D., R. Storrs Willis, 1850" (soprano e baixo escritos; harmonização sem crédito). Está encadernada no item <https://archive.org/details/bwb_T3-CBR-617> (rotulado como "Order of worship... 1866", mas o volume traz o hinário de 1920 depois da liturgia de 1866; imagem na página 274 do PDF: `https://archive.org/download/bwb_T3-CBR-617/bwb_T3-CBR-617.pdf`). Pelo prazo de publicação (1920) a edição está livre nos EUA; a renovação não foi pesquisada.
- **Edição citada pelo ABC, não aberta:** *An Order of Worship for the Reformed Church in the United States*, Filadélfia, 1866, hino 63. Não está nos itens do Internet Archive que abri (os de 1867 e 1869 não têm o hino).
- Leitura visual da página de 1920: a tonalidade (si bemol), o compasso (6/8), a anacruse, as fermatas dos finais de frase e o contorno da melodia da 1ª frase coincidem com o `.ly`. **Não foi conferida nota a nota** a harmonia de alto, tenor e baixo contra a página.

## Comparação do `.ly` com a edição datada e com o ABC (conferência feita em 2026-12-22)

Método: o `.ly` foi lido com o próprio leitor do gerador (`tools/exemplo/lilypond.py`) e o ABC com um leitor à parte; as quatro vozes foram comparadas voz a voz, por início e altura de cada nota (ligaduras unidas). Os arquivos baixados ficaram fora do repositório e nenhum código baixado foi executado.

- **Soprano:** as alturas coincidem com o ABC em todas as notas (66 de 66), com **uma diferença de ritmo**: na 3ª frase ("good will to men"), o `.ly` repete o sol (`g'8 g'8`) onde o ABC (e a página de 1920) trazem um sol de semínima. Por isso o soprano do `.ly` tem 67 notas e o do ABC 66. A letra foi alinhada ao `.ly` (nota repetida marcada `_`).
- **Alto:** 54 de 56 notas coincidem em início e altura (diferem a anacruse da 2ª frase, ré no `.ly` e fá no ABC, e uma nota da 5ª frase); **tenor:** 60 de 61 (uma nota na 3ª frase); **baixo:** 55 de 57 (a anacruse da 2ª frase e uma nota na 3ª).
- A figura pontuada das notas finais de frase está escrita no `.ly` como `c''4. ( c''4 )` (ligadura de mesma altura) e no ABC como nota ligada: mesma duração.
- O `.ly` **não foi alterado**. Não foi aberta a edição de 1866 que o ABC cita; a divergência da nota repetida do soprano é do `.ly` (do Mutopia) contra o ABC e a página de 1920.

## Licenças

- **Música (`carol.ly`)**: Mutopia Project, digitação de Steve Dunlop (2008, fonte declarada www.cyberhymnal.org). Licença: "Public Domain" (`copyright = "Public Domain"`; rodapé "placed in the public domain by the typesetter", <http://creativecommons.org/licenses/publicdomain>); regras do Mutopia em <https://www.mutopiaproject.org/legal.html>. A dedicação cobre a **digitação**; não prova sozinha quem harmonizou as quatro vozes. Página da peça: <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1231>; arquivo: <https://www.mutopiaproject.org/ftp/WillisRS/carol/carol.ly>.
- **Letra (`.abc` do Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/It_Came_Upon_A_Midnight_Clear/It_Came_Upon_A_Midnight_Clear-Carol.abc>. Cabeçalho: "copyright: public domain"; fonte da música "Order of worship for the Reformed Church in the United States, 1866 Hymn 63 (declarado pelo ABC; a edição de 1866 não foi aberta)". O repositório espelho (mzealey/openhymnal, último commit 2017-01-21, `d35811b2d5c9b0bbc5887d60a2936454815416e8`) não tem arquivo de licença; o domínio público é declaração do mantenedor, sem garantia. Termos do projeto: <https://openhymnal.org/copying.html>. O texto em si está livre pelo óbito dos autores (acima).

## Escolhas editoriais

- **Estrofes: 5** (as de Sears, na ordem usual; a edição de 1920 omite a 3ª "Yet with the woes"). Letra do ABC, 8 versos por estrofe, alinhada às 67 notas do soprano (as notas ligadas não levam sílaba; as repetições e notas extras sob a mesma sílaba levam `_`). "blessed" está com 2 sílabas ("bless- ed") no verso 2 da estrofe 2; "love‐ _ song" e "pro- _ phet‐ bards" usam o hífen U+2010 para não confundir com a marca de continuação.
- **Tom e andamento:** si bemol maior, 6/8, anacruse de colcheia; andamento 85 (o do MIDI do Mutopia; o ABC marca 60).
- **Títulos:** original "It Came Upon the Midnight Clear" (o primeiro verso de Sears e a edição de 1920 são "the midnight clear"); `titulos` pt e es são tradução descritiva do título feita para este pacote. Nenhuma tradução da letra foi usada.
- **Gerador:** conferido em pasta temporária; ver o relatório da PR.

## O que falta provar

Achar a edição de origem da harmonização (1866 ou anterior) e conferir as quatro vozes nota a nota; decidir sobre o sol repetido do soprano na 3ª frase (o `.ly` o repete, a página de 1920 e o ABC não); confirmar que a edição de 1920 não tem renovação de direitos nos EUA, se um dia ela for usada como fonte da música.

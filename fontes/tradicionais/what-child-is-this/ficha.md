# Ficha: What Child Is This? (Greensleeves), hino 8 do pacote "Hinos tradicionais"

Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-22. Não é parecer jurídico.

## Risco: B, o mais frágil do lote (aceito pelo responsável em 2026-12-22)

- **Provado:** a melodia é tradicional inglesa anônima ("Greensleeves", séc. XVI); a letra é de William Chatterton Dix (óbito conferido em duas fontes, abaixo), publicada numa edição datada de 1878 (e, segundo o Open Hymnal, de 1871) como "Carol 9"; a melodia do `.ly` (soprano) coincide com a do ABC e com a estrutura da página.
- **Não provado (o que falta):** a **harmonização do `.ly` não foi achada em nenhuma edição datada**. O ABC do Open Hymnal diz `S: Music source: 'Lutheran Worship' Hymnal, 1982 Hymn 61. very tiny changes from "The Sunday school hymnal and service book", 1871` (livro **protegido**), e o Open Hymnal lista este hino no `hymnal-todo.txt` como "FIXED" (a série de 1982 que o mantenedor refez). Por isso **o arranjo do ABC não foi usado** e a música é só a do `.ly` do Mutopia, de origem não provada. As vozes de baixo do `.ly` **divergem bastante do ABC** (abaixo), o que indica que não é o arranjo de 1982, mas **não prova de onde vem**, e o contralto tem notas suspeitas (abaixo). Para subir a A: conferir nota a nota a página de 1878 (ou achar a de 1871) ou transcrever uma edição datada.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `greensleeves.ly` | Música (SATB, sem letra), do Mutopia Project, **sem alteração** | `e580b31e882580d7f96d52e8aafd79b8e2f4e89ad9b32c360af9f5814a2d7a37` |
| (não copiado aqui) `What_Child_Is_This-Greensleeves.abc` | Só comparação e guia do alinhamento da letra, do Open Hymnal | `ac1df40db69a32bf52557c4a2b4acad8dd8967e04e2f5ac0c2b9e172dd4d645c` |
| (não copiadas aqui) imagens da edição de 1878 | folhas n191 e n192 | `9c39816dd861d7a4a2db434987b73d84704043803314743deeb9e9de53d13e26` e `b9d4e1db5d09516060b2624b5ab716d1e6a38f658ca9e3906575a09bc2c539c5` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 8; `hinario.id` provisório `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1865) | William Chatterton Dix | 14/06/1837 / 09/09/1898 | Wikidata Q2502394 <https://www.wikidata.org/wiki/Q2502394> (SNAC, IMSLP, Find a Grave) | Wikipédia (en) <https://en.wikipedia.org/wiki/William_Chatterton_Dix>. **O ABC do Open Hymnal escreve "1837-1865": o 1865 é o ano da letra, não o do óbito** |
| Melodia "Greensleeves" | Anônima (tradicional inglesa, séc. XVI) | não se aplica | O Mutopia diz "Traditional; 16th Century English melody" | O ABC diz "16th Century English Traditional" |
| Harmonização | **Desconhecida** | desconhecido | O `.ly` não a credita | Ver risco |

Brasil: Dix (1898) livre desde 1º/jan/1969; melodia anônima, domínio público (art. 45, II); harmonização de autor desconhecido e data não provada: se for de edição de 1878 ou anterior, livre (art. 43). EUA: publicado até 1930, livre. **Se a harmonização vier de edição posterior a 1930 (por exemplo de 1982), estaria protegida nos EUA**, e é exatamente o que o ABC sugere para o dele; o `.ly` difere do ABC, mas isto não afasta a dúvida.

## Edição datada

*The Sunday School Hymnal and Service Book*, ed. Charles Lewis Hutchins, Medford, Mass., **1878** (exemplar do Internet Archive; o Open Hymnal cita a de 1871, que não foi achada), "Carol 9": "What Child is this?", 6/8, 3 estrofes: <https://archive.org/details/dayschool00hutc> (folhas n191, a música, e n192, o texto: `https://archive.org/download/dayschool00hutc/page/n191_w1800.jpg` e `.../n192_w1400.jpg`, baixadas para pasta temporária fora do repositório). A página é de baixa resolução e a música ocupa duas folhas; **não fiz a comparação nota a nota** com o `.ly`. O texto das 3 estrofes confere com o ABC.

## Conferência da música (feita em 2026-12-22)

- **`.ly` x ABC, programático, voz a voz:** soprano 69/71 notas com mesmo início e altura (duas notas diferem de altura: tempo 34,5, ré sustenido no `.ly` e ré natural no ABC; tempo 38,75, dó natural e dó sustenido), **contralto 53/70**, tenor 48/58, baixo 52/59: as harmonizações **são diferentes**. O contralto do `.ly` tem notas dó5 (`c''`) em vários pontos (por exemplo nos tempos 2,75 e 14,75), onde o ABC tem notas graves: **parece defeito de digitação do Mutopia**, não conferido.
- **`.ly` x página de 1878:** só estrutura e armadura (um sustenido, 6/8 com anacruse de colcheia, 4 frases de 4 compassos com repetição); a harmonização **não foi conferida**.
- O arquivo traz um arco entre duas notas do soprano ("laud, " e a seguinte); o gerador conta as duas como uma só nota com sílaba (70 marcas por estrofe, 71 notas).

## Licenças

- **Música (`greensleeves.ly`)**: Mutopia Project, "Greensleeves (hymntune)", digitação de Steve Dunlop, 2014-03-30 (id 1247), <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1247>, arquivo <https://www.mutopiaproject.org/ftp/Traditional/greensleeves/greensleeves.ly>. `license = "Public Domain"` no cabeçalho; "placed in the public domain by the typesetter", <http://creativecommons.org/licenses/publicdomain>; regras em <https://www.mutopiaproject.org/legal.html>. Cobre a **digitação**; não prova a harmonização. Fonte declarada: cyberhymnal.org.
- **ABC (Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/What_Child_Is_This/What_Child_Is_This-Greensleeves.abc> (espelho, commit `d35811b2d5c9b0bbc5887d60a2936454815416e8`); "copyright: public domain", sem arquivo de licença, termos em <https://openhymnal.org/copying.html>. **Não está no repositório e o arranjo dele não foi usado** (campo `S:` cita o *Lutheran Worship*, 1982). Dele veio só o alinhamento letra x nota do soprano (melodia idêntica), conferido contra o texto de 1878.

## Escolhas editoriais

- **Estrofes:** as 3 da edição de 1878 (iguais às do ABC). Texto da página de 1878, com as maiúsculas dela ("Who", "Angels", "Flesh", "Cross", "Virgin"), "Good Christian, fear" (o ABC escreve "Christians"), "the song on high" (o ABC, "a song"), "es-tate" (o ABC, "e-state", mesma contagem).
- **Alinhamento:** 70 marcas por estrofe (71 notas, uma sob arco); melismas com `_`; o gerador confere a contagem.
- **Tom e andamento:** o arquivo escreve em sol maior, 6/8, a melodia em mi menor; sem transposição; andamento 70, o do comentário `%Q:1/4=70` embutido no `.ly` (o ABC marca 80); o `\midi` do `.ly` não traz andamento.
- **Títulos:** `titulo` é "What Child Is This?" (a página diz "What Child is this?"); `titulos` pt "Que criança é esta?" e es "¿Qué niño es éste?" são tradução descritiva do título feita para este pacote; "Greensleeves" é o nome da melodia e não entra no título. Nenhuma tradução da letra.

## Como gerar (só para conferir)

```sh
python3 tools/gerar-exemplo.py --fontes fontes/tradicionais --saida <pasta fora do repositório> --id tradicionais --nome "Hinos tradicionais" --aplicar
```

# Ficha: Nearer, My God, to Thee (Bethany), hino 3 do pacote "Hinos tradicionais"

Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-23. Não é parecer jurídico. **Em inglês.**

## Risco: B (aceito pelo responsável em 2026-12-22)

- **Provado:** letra de Sarah Flower Adams (óbito 1848) e melodia **e** harmonização de Lowell Mason (óbito 1872), ambos com óbito em duas fontes (abaixo); a edição datada (*The Sabbath Hymn and Tune Book*, 1859, organizada pelo próprio Mason) traz música, harmonização em quatro vozes e os cinco versos de Adams. Brasil (vida + 70 anos) e EUA (publicado até 1930): livre nos dois, com folga.
- **Não provado (o que falta):** a conferência **nota a nota** das quatro vozes do ABC contra a imagem da página de 1859 (feita só em estrutura: tom, 6/4, 16 compassos, repetição do verso "Nearer, my God, to thee" e a forma da letra). É por isso que fica em B e não em A.
- **Este hino NÃO usa o Mutopia** (o Mutopia não tem "Bethany") **nem o hinário principal do usuário** (as transcrições, a edição e a tradução dele têm direitos próprios): só o ABC do Open Hymnal, conferido contra a edição de 1859.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `nearer-my-god-to-thee.ly` | **Transcrição própria** do projeto (sol maior, 6/4, SATB, sem letra), feita por conversão programática do ABC do Open Hymnal e conferida (estrutura) contra a página de 1859; **não é cópia de nenhuma edição digital** | `59fe0a90a5494b35279107ead2a9de7383e4b26930f630fa62a1bf35cf43f554` |
| (não copiado aqui) `Nearer_My_God_To_Thee-Bethany.abc` | Origem das notas e do alinhamento, do Open Hymnal | `a01cf37582dd41351ee4ba58e82ce70908935dfbf5939ce6afc1ca7664fa9f75` |
| (não copiada aqui) imagem da página 244 | `https://archive.org/download/sabbtune00maso/page/n249_w1600.jpg` | `268b441206efe4e1c9d3fb1a75d9dfba7fc00126b2ddcdcfd162bd5d7b863444` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 3; `hinario.id` `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1841) | Sarah Fuller Flower Adams | 22/02/1805 / 14/08/1848 | Wikipédia (en) <https://en.wikipedia.org/wiki/Sarah_Flower_Adams> | Wikidata Q269879 <https://www.wikidata.org/wiki/Q269879> |
| Música "Bethany" (1856) e harmonização (1859) | Lowell Mason | 08/01/1792 / 11/08/1872 | Wikipédia (en) <https://en.wikipedia.org/wiki/Lowell_Mason> | Wikidata Q1349257 <https://www.wikidata.org/wiki/Q1349257>; a ficha do exemplar do Internet Archive dá "Mason, Lowell, 1792-1872" como autor da coletânea |
| Letra (estrofes 3 a 5 do Open Hymnal; **não usadas**) | Hervey D. Ganse (1822-1891) e Edward H. Bickersteth Jr. (1825-1906) | só pelo cabeçalho do ABC | | |

Brasil: Adams (1848) livre desde 1º/jan/1919; Mason (1872) livre desde 1º/jan/1943; EUA: publicado em 1859, livre. Nenhum co-autor vivo depois de 1955. O Open Hymnal dá a música como de Mason (1856) e a harmonização ("setting") como de Mason (1859); a página de 1859, de um hinário organizado por Mason, traz a tune "BETHANY" sem outro nome de harmonizador, o que é coerente com isso mas **não é uma prova independente** da autoria da harmonização.

## Edição datada (conferência de 2026-12-23)

*The Sabbath Hymn and Tune Book for the Service of Song in the House of the Lord*, ed. Lowell Mason (com E. A. Park e Austin Phelps), Nova York, Mason Brothers, **1859**: <https://archive.org/details/sabbtune00maso> (a imagem n249 é a página impressa 244: "BETHANY. 6s & 4s", música; hino **989** "Nearer, my God, to Thee", 5 estrofes e o indicador de repetição `||: Nearer, my God, to thee, :||`). O ABC do Open Hymnal cita exatamente "The Sabbath Hymn and Tune Book, 1859 page 244. Ed. Lowell Mason".

Leitura visual da página: um sustenido na armadura (sol maior), três sistemas (16 compassos no total), quatro vozes em duas pautas, a mesma divisão da letra (linhas de 6, 4, 6, 4, 6, 6, 6, 4 sílabas) e a repetição do verso 6. **Não foi conferida nota a nota.**

**Conferência programática:** a transcrição `.ly` foi relida com o leitor do gerador e comparada voz a voz com o ABC (início e altura de cada nota, ligaduras unidas): soprano 47/47, alto 47/47, tenor 47/47, baixo 45/45 (100%), 96 tempos (16 compassos de 6/4).

## Licenças

- **Transcrição (`nearer-my-god-to-thee.ly`)**: licença do projeto, como obra derivada de obra livre.
- **ABC (Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/Nearer_My_God_To_Thee/Nearer_My_God_To_Thee-Bethany.abc> (espelho, commit `d35811b2d5c9b0bbc5887d60a2936454815416e8`, 2017-01-21); "copyright: public domain", sem arquivo de licença no espelho; termos em <https://openhymnal.org/copying.html>. Declaração do mantenedor, sem garantia; **o ABC não está no repositório** (as notas, porém, vieram dele e a fonte dele é de 1859).

## Escolhas editoriais

- **Estrofes: 5** (as de Adams, como na edição de 1859). O texto é o **da página de 1859**, não o do ABC: o ABC tem, nas estrofes 1 e 2, uma redação posterior ("Though like the wanderer, the sun gone down") e, nas 3 a 6, estrofes de Ganse e Bickersteth que não estão na página; ficaram de fora. A página escreve "heaven" e "given"; "heav'n" conta uma sílaba para casar com as 4 notas ("Steps up to heav'n").
- **Alinhamento:** 44 marcas por estrofe (a nota de duas ligaduras de mesma altura não leva sílaba); melismas com `_` ("That _ rais- eth me", "My _ rest a stone", "Beth- _ el I'll raise", "Up- _ ward I fly", "Near- _ er to thee"). Os dois "Nearer, my God, to thee" do fim repetem o sinal de repetição da página, escritos nas notas. O gerador conferiu a conta de cada estrofe.
- **Tom e andamento:** sol maior, 6/4; andamento **72** semínimas por minuto, escolha editorial (o ABC marca 160, o que não serve a um hino lento; o Mutopia não tem a peça).
- **Títulos:** original "Nearer, My God, to Thee"; `titulos` pt e es são tradução descritiva do título feita para este pacote.
- **Traduções para português e espanhol: NÃO incluídas.** O Hymnary lista "Mais perto quero estar, meu Deus, de ti" (João Gomes da Rocha, 1888) e, em espanhol, "Más cerca, oh Dios, de ti" (atribuída a Juan B. Cabrera, 1837-1916, ou anônima, conforme o hinário) e "Cerca de Ti, Señor" (Thomas M. Westrup, 1837-1909, e outra de Juan A. Espinosa, protegida): <https://hymnary.org/text/mais_perto_quero_estar_meu_deus_de_ti>, <https://hymnary.org/text/cerca_de_ti_senor_quiero_morar>. **Nenhuma edição datada do texto foi aberta nem o óbito dos tradutores foi fechado em duas fontes**: classificação C por ora (adicionar só com prova).

## O que falta provar

Conferir nota a nota as quatro vozes contra a página 244 (e, se possível, contra uma segunda edição de Mason, por exemplo a de 1868); só então o hino sobe para A.

# Ficha: It Is Well With My Soul (Ville du Havre), hino do pacote "Hinos tradicionais"

**FORA DO PACOTE (2026-12-23): esta pasta está em `fontes/tradicionais/_pendentes/`, que o `juntar-letras.py` não lê; o hino não entra no `letras.json` nem no primeiro pacote `tradicionais`, porque a prova da harmonização (página de 1921 com "Copyright 1918, The John Church Co.") não veio. Para devolvê-lo: provar, `git mv` de volta para `fontes/tradicionais/it-is-well/`, pôr o `numero` no fim da fila (o próximo local livre, nunca reaproveitar número publicado) e rodar `tools/juntar-letras.py --pacote tradicionais --aplicar`.** Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-23. Não é parecer jurídico. **Em inglês.**

## Risco: B (aceito pelo responsável em 2026-12-22), **o mais frágil do lote**

- **Provado:** letra de Horatio G. Spafford (óbito 1888) e música de Philip P. Bliss (óbito 1876), com óbito em duas fontes (abaixo): livres no Brasil e nos EUA (obra de 1873/1876).
- **Não provado (o que falta):** (1) a edição em que o Open Hymnal se baseia, *The Evangelical Hymnal* de 1921, traz na página o aviso **"Copyright, 1918, by The John Church Co. Used by per."**; não sei a que o aviso se refere (a harmonização? o refrão?), nem quem a assina. Pelo prazo (publicada em 1918) a edição está livre nos EUA (95 anos, expirou até 2013) e, se a harmonização for anônima, no Brasil (art. 43 da Lei 9.610/98: 70 anos da publicação, livre desde 1989), mas, **se houver um harmonizador nomeado vivo depois de 1955, o Brasil não estaria livre**; (2) a conferência nota a nota das quatro vozes contra a página (só a estrutura foi conferida); (3) uma edição **mais antiga** (por exemplo *Gospel Hymns*, 1870-1880) em que a harmonização apareça sem aviso; **não foi aberta**.
- Se a prova de (1) ou (3) não aparecer, **retire este hino** (a pasta é independente).

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `it-is-well.ly` | **Transcrição própria** do projeto (ré bemol maior, 4/4, SATB, sem letra, com o refrão), feita por conversão programática do ABC do Open Hymnal e conferida (estrutura) contra a página de 1921; **não é cópia de nenhuma edição digital** | `93f9c63e171144519f55b09006aad4dc9d8440ef1c558a019fe579e20103a582` |
| (não copiado aqui) `It_Is_Well_With_My_Soul-It_Is_Well-Ville_Du_Havre.abc` | Origem das notas e do alinhamento, do Open Hymnal | `ab0e8eeb841e7b30f2b9494b8ed068cf30e22233e6975b72827f49de53e39bb7` |
| (não copiado aqui) `villeduh.ly` do Mutopia | Só comparação, **não usado** | `5804c3713f792404e2a85efc7207b5467bcee5e511739320eabed65d2f1bb0cc` |
| (não copiada aqui) imagem da página de 1921 | `https://archive.org/download/evangelicalhymna00evan/page/n181_w1600.jpg` | `ba8cb3adc35174285090ba96fd35888b3ac3fa78ef0a86b24afb2cc01349f05f` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 5; `hinario.id` `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1873) | Horatio Gates Spafford | 20/10/1828 / 1888 (a Wikipédia diz 25/09/1888, o Wikidata 16/10/1888: o dia diverge, o ano não) | Wikipédia (en) <https://en.wikipedia.org/wiki/Horatio_Spafford> | Wikidata Q3306153 <https://www.wikidata.org/wiki/Q3306153>; Open Hymnal ("1828-1888") |
| Música "Ville du Havre" (1876) e harmonização | Philip Paul Bliss | 09/07/1838 / 29/12/1876 | Wikipédia (en) <https://en.wikipedia.org/wiki/Philip_Bliss> | Wikidata Q898625 <https://www.wikidata.org/wiki/Q898625>; Mutopia, cabeçalho de `villeduh.ly` ("Philip Paul Bliss (1838-1876), 1876") |

Brasil: Spafford (1888) livre desde 1959; Bliss (1876) livre desde 1947. EUA: publicado até 1930 é livre. O Open Hymnal escreve "Music and Setting: Philip P. Bliss, 1876": declaração do mantenedor; a página de 1921 não credita outro harmonizador além do aviso de 1918.

## Edição datada (conferência de 2026-12-23)

*The Evangelical Hymnal*, Cleveland, Board of Publication of the Evangelical Church, **1921** (o Internet Archive marca "NOT_IN_COPYRIGHT"): <https://archive.org/details/evangelicalhymna00evan> (imagem n181, página impressa 152; hino **208**, "IT IS WELL WITH MY SOUL 11 8 11 9. With Refrain", H. G. Spafford, Philip P. Bliss, 4 estrofes e o refrão; aviso "Copyright, 1918, by The John Church Co. Used by per."). O ABC cita "The Evangelical Hymnal, 1921 Hymn 208".

Leitura visual da página: cinco bemóis (ré bemol maior), 4/4, anacruse, quatro vozes, a letra das 4 estrofes alinhada às notas (o alinhamento da estrofe 4 foi lido da página) e o refrão ("It is well... with my soul... It is well, it is well with my soul. Amen"). **Não foi conferida nota a nota.**

**Conferência programática:** a transcrição `.ly` relida com o leitor do gerador coincide **100%** com o ABC (soprano 57, alto 54, tenor 54, baixo 56 notas).

**Mutopia x ABC (não usado):** o `villeduh.ly` está escrito um semitom abaixo (dó maior) e, comparado com o ABC já transposto, o soprano coincide em 55/57 notas, o alto em 49/54, o tenor em 50/54 e o baixo em 54/56; as diferenças são algumas notas do alto e do tenor e meio tempo a mais no refrão (o Mutopia tem 85 tempos contra 84). Como o ABC cita a página de 1921 e o Mutopia não cita fonte datada, a transcrição segue o ABC; **a escolha entre as duas não foi decidida na página nota a nota**.

## Licenças

- **Transcrição (`it-is-well.ly`)**: licença do projeto, como obra derivada de obra livre (risco B).
- **ABC (Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/It_Is_Well_With_My_Soul/It_Is_Well_With_My_Soul-It_Is_Well-Ville_Du_Havre.abc> (espelho, commit `d35811b2d5c9b0bbc5887d60a2936454815416e8`, 2017-01-21); "copyright: public domain"; sem arquivo de licença no espelho; termos em <https://openhymnal.org/copying.html>. Declaração do mantenedor, sem garantia; **não está no repositório**.
- **Mutopia `villeduh.ly`**: "Public Domain" (digitador Steve Dunlop, 2008-02-19), <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1301>. Só comparação; **não copiado nem usado**.

## Escolhas editoriais

- **Estrofes: 4** (as da página de 1921: "When peace, like a river", "Though Satan should buffet", "My sin, oh, the bliss" e "And, Lord, haste the day"); as estrofes 4 e 5 do ABC ("For me, be it Christ", "But, Lord, 'tis for Thee") **não estão na página** e ficaram de fora. Texto da página ("hast", "hath", "Christ hath regarded"); o ABC traz "has" e "has re- gar- ded".
- **Estrofe 4:** o ABC só a traz como bloco de texto sem alinhamento; alinhei os versos às mesmas notas das outras estrofes, **seguindo o espaçamento da página** (decisão editorial minha; o "faith" ocupa a nota dupla ligada por arco, como "attendeth" na estrofe 1).
- **Refrão:** cantado depois de cada estrofe, com "It is" nas duas notas finais da estrofe (o ABC só escreve essas duas sílabas na estrofe 1 e marca `_ _` nas outras; escrevi "It is" em todas para que o refrão apareça por inteiro). As notas de ligadura de prolongamento (sobre "well" e "soul") não levam sílaba.
- **Tom, andamento e fermata:** ré bemol maior (o da página); andamento **88** (escolha editorial; o ABC marca 100); a fermata do refrão não foi transcrita. O "Amen" da página não foi transcrito.
- **Títulos:** original "It Is Well With My Soul"; `titulos` pt e es são tradução descritiva feita para este pacote. Nenhuma tradução da letra.

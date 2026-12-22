# Ficha: O Come, O Come, Emmanuel (Veni, Veni, Emmanuel), hino 7 do pacote "Hinos tradicionais"

Pasta própria para poder remover ou separar o hino depois. Nada daqui está publicado nem embutido no app. Pesquisa e conferência de 2026-12-22. Não é parecer jurídico.

## Risco: B (aceito pelo responsável em 2026-12-22)

- **Provado:** a melodia é cantochão anônimo (processional francês, séc. XV); a letra inglesa é de John Mason Neale (óbito conferido em duas fontes, abaixo); a edição datada (*Common Service Book*, 1917) traz a música e o texto, e as quatro vozes do `.ly` foram tiradas de um ABC cuja fonte é essa edição e **conferidas contra a página** em pontos-chave.
- **Não provado (o que falta):** o **harmonizador** da edição de 1917 não é creditado na página (a harmonização lembra a de Thomas Helmore no *Hymnal Noted*, 1851/1856, mas isso **não foi provado**) e a comparação com a imagem **não foi nota a nota nas quatro vozes**. Se for de Helmore (1811-1890), está livre em qualquer caso; se for anônima de 1917, vale o art. 43 da Lei 9.610/98 (70 anos da primeira publicação, livre desde 1988), **pendente de advogado**. Nos EUA, obra de 1917 está livre.
- **Este hino NÃO usa o arquivo do Mutopia:** o `.ly` do Mutopia ("Veni Emmanuel (hymntune)", id 1300) tem dois defeitos (abaixo). Em vez dele há uma **transcrição própria do projeto**, no mesmo padrão da `silent-night` (hino 1).

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `veni-emmanuel.ly` | **Transcrição própria** do projeto (sol maior, 4/4, SATB, sem letra), feita por conversão programática do ABC do Open Hymnal e conferida contra a página de 1917; **não é cópia de nenhuma edição digital** | `a68dd734e45c324215a9c72de67af18bcfe184573a706eeadd0883043b06c9c4` |
| (não copiado aqui) `O_Come_O_Come_Emmanuel-Veni_Emmanuel.abc` | Origem das notas e do alinhamento, do Open Hymnal | `21b6f924669bdc38500f3aae88e2518334f43c314a33f7578c4d31ee87a9a8aa` |
| (não copiado aqui) `veniemma.ly` do Mutopia | Só comparação, **não usado** | `985895a084729980da17758720e4aa0db3a86bb7fca9dde9a1db33874572be07` |
| (não copiada aqui) imagem da página de 1917 | Hino 1, página 3 | `e5b7e2747b2c67c12a36edb3e6f8d89109131f1248518db28d04872939fadcf6` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 7; `hinario.id` provisório `tradicionais`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra inglesa (1851; rev. 1861) | John Mason Neale (do latim anônimo, antífonas "O" do séc. XI/XII; texto latino do séc. XVIII) | 24/01/1818 / 06/08/1866 | Wikidata Q246018 <https://www.wikidata.org/wiki/Q246018> (BnF, SNAC, IMSLP) | Wikipédia (en) <https://en.wikipedia.org/wiki/John_Mason_Neale> |
| Melodia "Veni Emmanuel" | Anônima (cantochão francês, séc. XV) | não se aplica | A página de 1917 diz "Ancient Plain Song" | O Mutopia e o ABC dizem "15th century French" |
| Harmonização atribuída por tradição | Thomas Helmore (*Hymnal Noted*, 1851/1856) **não provada** | 07/05/1811 / 06/07/1890 | Wikidata Q246073 <https://www.wikidata.org/wiki/Q246073> | Wikipédia (en) <https://en.wikipedia.org/wiki/Thomas_Helmore> |

Brasil: Neale (1866) livre desde 1º/jan/1937; melodia anônima, domínio público (art. 45, II); Helmore (1890) livre desde 1961; harmonização anônima de 1917 livre desde 1988 (art. 43). EUA: publicado até 1930, livre. O prazo mais restritivo (o do art. 43, se anônima) já passou.

## Edição datada

*Common Service Book of the Lutheran Church*, Filadélfia, Board of Publication of the United Lutheran Church in America, **1917** (primeira edição; o exemplar digitalizado é catalogado como 1918, mesma obra), hino 1 "VENI, VENI, EMMANUEL 88, 88, 88" ("Ancient Plain Song"; "Latin Antiphons, XI Century; Latin Hymn, XVIII Century; Tr. John Mason Neale, 1851, 1861"), Advent, 4 estrofes e refrão, sol maior, 4/4 (C), 4 vozes: <https://archive.org/details/commonservicebo00unit> (folha n318, `https://archive.org/download/commonservicebo00unit/page/n318_w1400.jpg`, baixada para pasta temporária fora do repositório). O Open Hymnal cita essa edição ("Music source: ULCA Hymnal, 1917 Hymn 1"). Os outros exemplares do Internet Archive da mesma obra não foram abertos.

## Conferência da música (feita em 2026-12-22)

- **Mutopia x ABC, programático:** o `.ly` do Mutopia está escrito em **colcheias** onde o ABC (e a página) têm semínimas (todas as durações pela metade, em 4/4 com 8 notas por compasso), e **perde 2 tempos no final do refrão** (a nota longa "G3" do segundo "Rejoice" sai como uma colcheia nas quatro vozes: o total do `.ly` fica 2 tempos menor). Normalizado o dobro, as quatro vozes do Mutopia e do ABC coincidem em 51/59 (soprano), 47/55, 46/54 e 52/61 (baixo) notas, **todas as diferenças depois do refrão**, mais **uma nota do baixo** no tempo 3: o Mutopia escreve dó3 e o ABC si2.
- **Página de 1917 x ABC (leitura visual):** a nota do baixo do compasso 2 é **si2** (a do ABC; o Mutopia erra); o "G." (sol pontuado) no fim do refrão, seguido da anacruse "lá" da segunda metade, **confere com o ABC** (o Mutopia perde esse valor); a estrutura (frases, refrão, "Amen") confere. **Não conferi cada altura das 4 vozes na imagem.**
- **Transcrição:** `veni-emmanuel.ly` sai do ABC por conversão programática (alturas pela armadura e pelos acidentes de cada compasso, durações em semínimas), sem as ligaduras de expressão (as notas "sob arco" da melodia vão com `_` na letra). Total: 76 semínimas (anacruse de 1 + 19 compassos, o último de 3), 59 notas no soprano.

## Licenças

- **Transcrição (`veni-emmanuel.ly`)**: licença do projeto, como obra derivada de obra livre; a harmonização é tratada como anônima de 1917 (risco B).
- **ABC (Open Hymnal)**: <https://github.com/mzealey/openhymnal/blob/master/Complete/O_Come_O_Come_Emmanuel/O_Come_O_Come_Emmanuel-Veni_Emmanuel.abc> (espelho, commit `d35811b2d5c9b0bbc5887d60a2936454815416e8`, 2017-01-21); "copyright: public domain", sem arquivo de licença no espelho; termos em <https://openhymnal.org/copying.html>. Declaração do mantenedor, sem garantia; **não está no repositório** (as notas, porém, vieram dele, conferidas na página de 1917, e a fonte dele é livre nos EUA).
- **Mutopia `veniemma.ly`**: "Public Domain" (digitador Steve Dunlop, 2008-02-19), <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1300>. Só comparação; **não foi copiado nem usado**.

## Escolhas editoriais

- **Estrofes:** as 4 da página de 1917 (Emmanuel; Rod of Jesse; Day-Spring; Key of David), cada uma com o refrão "Rejoice! Rejoice! Emmanuel / Shall come to thee, O Israel!". A estrofe "O come, Thou Wisdom from on high" do ABC **não está na página** e não foi usada.
- **Texto:** o da página de 1917. A estrofe 3 (Day-Spring) usa os versos 3 e 4 **da página** ("And drive away the shades of night, / And pierce the clouds and bring us light!"); o ABC traz outros ("Disperse the gloomy clouds of night, / And death's dark shadows put to flight"). Alinhei esses dois versos às notas, **decisão editorial minha** (o texto é da página; a colocação das sílabas não vem de edição alguma). "Is-ra-el" dividido assim (o ABC escreve "I-sra-el"); "vic-t'ry o'er" em duas notas, como o ABC.
- **Alinhamento:** 59 notas do soprano, uma marca por nota; melismas com `_`; conferido por contagem em cada estrofe pelo gerador.
- **Tom e andamento:** sol maior (o ABC e a página têm um sustenido, e a melodia é em mi menor); sem transposição; andamento 112 semínimas por minuto (equivale ao `.mid` do Mutopia, que marca 56 por colcheia dobrada; o ABC marca 130).
- **Títulos:** `titulo` é o original "O Come, O Come, Emmanuel"; `titulos` pt "Ó vem, Emanuel" e es "Ven, oh ven, Emmanuel" são tradução descritiva do título feita para este pacote. Nenhuma tradução da letra.

## Como gerar (só para conferir)

```sh
python3 tools/gerar-exemplo.py --fontes fontes/tradicionais --saida <pasta fora do repositório> --id tradicionais --nome "Hinos tradicionais" --aplicar
```

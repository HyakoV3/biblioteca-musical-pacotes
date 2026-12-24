# Hino à Bandeira: ficha de procedência e risco

**FORA DO PACOTE (2026-12-23): esta pasta está em `fontes/civicos/_pendentes/`, que o `juntar-letras.py` não lê; a transcrição está INCOMPLETA (só a quadra, 8 compassos; falta o refrão "Recebe o afecto...", cuja página do scan de O Malho tem só 120 ppi e não se lê nota a nota) e tem dúvidas de leitura. Para devolvê-lo: transcrever o refrão a partir de uma fonte aberta mais nítida, `git mv` de volta para `fontes/civicos/hino-a-bandeira/`, pôr o `numero` no fim da fila (o próximo local livre) e rodar `tools/juntar-letras.py --pacote civicos --aplicar`.** Nada daqui está publicado.

Hino número 3 do pacote "Hinos cívicos" (id `civicos`, faixa 3001 a 3999), em **português**. Pasta própria para poder remover ou separar a obra depois. Pesquisa de 2026-12-23. Não é parecer jurídico.

**DIREITOS: risco baixo.** Letra e música de autores mortos há mais de 70 anos, publicadas em 1906 (livre nos EUA e, pelo prazo de vida + 70 anos, no Brasil), numa edição datada aberta, sem harmonização de terceiros (só a linha de canto, transcrição própria). **TRANSCRIÇÃO: INCOMPLETA E COM DÚVIDAS (ver "Dúvidas de transcrição"): só a "quadra" (8 compassos) foi transcrita; o refrão ("Recebe o afecto...") NÃO foi, porque a página 2 do scan tem 120 ppi. Não publicar sem revisão de um músico contra a edição datada.** Sem ato federal que adote o hino (a Lei 5.700/1971 não o cita).

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `hino-a-bandeira.ly` | **Transcrição própria** (lá bemol maior, 4/4, uma voz, sem harmonização), feita a olho a partir da imagem da edição datada; **não é cópia de nenhuma edição digital**. Só a quadra, sem o refrão | `50f921bb86f432904a0b0d984b78cf6cce2d8ef82ac061286f3d8cb47a6daba7` |
| (não copiado aqui) PDF do IMSLP #646967 | Imagem da edição datada, lida fora do repositório | `c7534dee213a541adbe49a24302b58e3ed9b66b2fde39bc6bf396d39c87def61` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 3; `hinario.id` `civicos`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1906) | Olavo Bilac | 16/12/1865 / 28/12/1918 | Academia Brasileira de Letras <https://www.academia.org.br/academicos/olavo-bilac> | Wikipédia (pt) <https://pt.wikipedia.org/wiki/Olavo_Bilac> |
| Música (1906) | Francisco Braga (Antônio Francisco Braga) | 15/04/1868 / 14/03/1945 | Wikipédia (en) <https://en.wikipedia.org/wiki/Francisco_Braga> | Museu Histórico Nacional, registro <https://atom-museuhistorico.museus.gov.br/downloads/antonio-francisco-braga-3.pdf> (o dia 14 conferido também em Música Brasilis, só a data; o dia 04/03 do Dicionário Cravo Albin é minoritário; o ano 1945 vale nos dois casos) |

Prazo (Lei 9.610/98, art. 41: 70 anos a contar de 1º de janeiro do ano seguinte ao óbito): letra livre no Brasil desde 01/01/1989; música livre desde **01/01/2016** (o mais restritivo). EUA: obra publicada até 1930 é livre. Direitos morais (crédito) são perpétuos: o crédito está em `creditos`.

## Edição datada

*O Malho*, nº 183, Rio de Janeiro, 1906, "Hymno á Bandeira, Música de Francisco Braga, Poesia de Olavo Bilac", linha de canto e piano, "Tempo de Marcha", lá bemol maior, 4/4, duas páginas (IMSLP #646967, <https://imslp.org/wiki/Hymno_%C3%A0_Bandeira_(Braga,_Ant%C3%B4nio_Francisco)>). Rótulo "Public Domain" do IMSLP (de quem enviou); a página não traz aviso de copyright. A **página 1** do PDF é uma imagem de 300 ppi (2507x3388) e dá para ler; a **página 2** é de **120 ppi** (928x1354): a pauta de canto fica com cabeças de nota de uns 9 pixels e **não se lê nota a nota**. Nada da edição da Funarte (2008) nem da Música Brasilis foi usado. As "partes" para banda do IMSLP (`fb_hino_a_bandeira_partes_*`) também não.

## O que foi transcrito

- **Quadra:** pausas de introdução fora (o canto entra depois de ~8 compassos de piano; o `.ly` abre direto na anacruse de 1,5 tempo `\partial 4.`), anacruse "Sal-ve", e 8 compassos até "...Pátria nos traz": 40 notas, 4 versos.
- Conferência estrutural: os compassos 1 e 5 ("lin-do pen-dão da es-pe-ran-ça" e "no-bre pre-sen-ça à lem-bran-ça") têm o mesmo ritmo e as mesmas alturas na imagem, e as pausas de 16 completam todos os compassos a 4 tempos (o gerador fecha as contas e a letra alinha em 10, 10, 10 e 9 notas por estrofe).
- **O refrão** (Recebe o afecto que se encerra / Em nosso peito juvenil, / Querido symbolo da terra, / Da amada terra do Brazil) e a **casa final** ("3ª vez, para acabar", D.C. 2 vezes) **não foram transcritos**. As estrofes 2 a 4 do Malho terminam com "Recebe o affecto, etc.": o refrão fica de fora das quatro.

## Dúvidas de transcrição (nota a nota, para quem for conferir)

Armadura de 4 bemóis (Si♭, Mi♭, Lá♭, Ré♭): nota na linha do Ré é Ré♭, salvo bequadro escrito. Alturas lidas por posição na pauta; o scan é litografia ruim (cabeças borradas, hastes cortadas).

1. **Anacruse** (Lá♭4 colcheia, Sol4 semínima): certa na altura; a pausa de abertura da pauta (meia pausa mais uma pausa que parece de colcheia) foi lida como completando a anacruse de 1,5 tempo.
2. **Compasso 1** (Fá4 sem., Mi♭4 col. pontuada, Fá4 semicolcheia, Sol4 sem., Lá♭4 col. pontuada, Si♭4 semicolcheia): ritmo claro; o agrupamento por vigas da última figura (col. pontuada + semicolcheia) foi inferido da viga dupla.
3. **Compasso 2** (Dó5 sem., Lá♭4 col. pontuada, pausa de semicolcheia, Ré♭5 sem., Dó5 sem.): o Ré♭5 e o Dó5 finais são a anacruse da frase 2 ("Sal-ve"); a figura que li como pausa de semicolcheia pode ser pausa de colcheia (a conta só fecha com semicolcheia). Uma ligadura sobre Dó5-Lá♭4 (ran-ça) foi vista e **não** escrita.
4. **Compasso 3** (Mi♭4 pontuada, Mi♭4 semicolcheia, Mi♭4, Lá♭4, Fá4 sem., Mi♭4, Ré4 bequadro): a 2ª nota (semicolcheia) pode ser Fá4; o Ré bequadro (cromatismo antes do Mi♭) tem o sinal pouco nítido.
5. **Compasso 4** (Mi♭4 sem. ligada a Mi♭4 colcheia, pausa de colcheia, Lá♭4, Sol4): clara.
6. **Compasso 5**: igual ao 1 (lido igual).
7. **Compasso 6** (Dó5 sem., Fá4 col. pontuada, pausa de semicolcheia, Si♭4 sem., Dó5 sem.): "bran-ça" como Dó5 e Fá4 (queda de quinta) com ligadura de expressão lida e **não** escrita; as duas notas finais são a anacruse de "A gran-".
8. **Compasso 7** (Ré♭5 sem., Dó5 col. pontuada, Sol4 semicolcheia, Mi5 **bequadro** sem., Sol4 col. pontuada, Ré♭5 semicolcheia): **o menos seguro da quadra** (página 2, 120 ppi): alturas lidas por posição, ritmo fechado pela soma. O Mi bequadro e a figura seguinte têm acidentes mal impressos.
9. **Compasso 8** ("traz"): lido Dó5 colcheia ligada por arco a Fá4 colcheia, depois pausas; no scan há ainda uma nota com bemol depois das pausas, que **foi deixada de fora** (seria a anacruse do refrão). **A nota e a duração de "traz" são suposição.**
10. **Andamento 108** é escolha editorial (a edição só diz "Tempo de Marcha").

## Escolhas editoriais

- **Letra:** estrofe 1 sob a música da edição (4 versos) e estrofes 2 a 4 ao pé da página, com a grafia atualizada ("Cruzeiro do Sul", "afecto" não aparece porque o refrão ficou de fora). Elisões ("da+es", "ça+à", "do+Sul", "bre+a+i-", "ça+e", "do+a-") escolhidas para fechar o número de notas; confirmar de ouvido.
- **Estrofes (contagem de marcas):** 10, 10, 10, 9 por estrofe, igual ao número de notas com sílaba da melodia.
- **Títulos:** `titulos` pt "Hino à Bandeira" e es "Himno a la Bandera" são o nome do hino (tradução descritiva, não de edição datada).
- **Variante:** uma fonte cita variante "juvenil" no refrão (O Malho x edições posteriores); não conferida (o refrão não entrou).

# Hino Nacional Brasileiro: ficha de procedência e risco

Hino número 1 do pacote "Hinos cívicos" (id `civicos`, faixa 3001 a 3999), em **português**. **SOMENTE a melodia em uníssono (UMA voz) e a letra oficial**: nenhuma harmonização, adaptação vocal ou arranjo foi feito ou usado (Lei 5.700/1971, art. 34). Pasta própria para poder remover o hino depois. Conferência de 2026-12-23. Não é parecer jurídico.

**RISCO: B (médio).** Obra e letra livres (autores mortos há mais de 70 anos; edição de 1913). O que pesa é (1) a transcrição é própria e a conferência nota a nota com o Anexo 7 oficial foi **só visual e parcial** (ver abaixo) e (2) o regime da Lei 5.700 (art. 35, contravenção por violação "de qualquer disposição") para quem reproduz um símbolo nacional; a lei não trata de reprodução da partitura, mas isso **não foi resolvido por advogado**.

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `hino-nacional.ly` | **Transcrição própria** do projeto da linha de canto (fá maior, 4/4, uma voz `Melodia`, sem acompanhamento) | `ede82ef1606c534dba02633fcee80a0d288561732b01c10cd493bb5fa3e9456f` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 1; `hinario.id` `civicos`; 2 estrofes) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1909; texto oficial de 1922) | Joaquim Osório Duque-Estrada | 29/04/1864 / 05/02/1927 | Academia Brasileira de Letras <https://www.academia.org.br/academicos/osorio-duque-estrada> | Wikipédia (pt) <https://pt.wikipedia.org/wiki/Os%C3%B3rio_Duque-Estrada> |
| Música (c. 1831) | Francisco Manuel da Silva | 21/02/1795 / 18/12/1865 | Wikipédia (pt) <https://pt.wikipedia.org/wiki/Francisco_Manuel_da_Silva> | Dicionário MPB / dicionariompb.com.br (ver relatório da levantamento prévio) |
| Adaptação vocal oficial (NÃO usada) | Alberto Nepomuceno | 1864 / 16/10/1920 | Wikipédia (pt) | IMSLP (só anos) |

Brasil (Lei 9.610/98, art. 41: vida + 70 anos desde 1º/jan seguinte ao óbito): letra livre desde 01/01/1998; música livre desde 01/01/1936. EUA: publicado até 1930 é livre (edição de 1913). **Prazo mais restritivo: já expirado nos dois.** Direitos morais (crédito) permanecem e estão nos `creditos`.

## Lei 5.700/1971 (texto consolidado, planalto.gov.br/ccivil_03/leis/l5700.htm; HTML bruto lido em 2026-12-23)

- Art. 6: o Hino Nacional é composto da música de Francisco Manoel da Silva e do poema de Joaquim Osório Duque Estrada, com a partitura e a letra dos **Anexos 3 a 7**; par. único: adaptação vocal em fá maior de Alberto Nepomuceno.
- Art. 24, I: andamento semínima = 120 (o `andamento` do hino é 120); II: tom de si bemol para execução instrumental simples; III: "far-se-á o canto sempre em uníssono" (daí UMA voz); IV: integral, sem repetição.
- **Art. 34: vedada a execução de arranjos vocais, exceto o de Nepomuceno.** Por isso o hino aqui é só a linha de canto; sem SATB, sem coro, sem piano. O app toca a melodia em uma voz com os instrumentos escolhidos; **a execução instrumental de arranjo depende de autorização presidencial** (art. 34) e não é feita aqui.
- Art. 35: violação de qualquer disposição é contravenção (multa). Não há regra de uso/reprodução da partitura.
- O "uníssono" do art. 24 III diz respeito ao canto; o app o reproduz como linha única.

## Edição datada e conferência

*Almanack do Correio da Manhã*, Rio de Janeiro, 1913, pp. 81-87 (IMSLP #781140, "Public Domain"; sem aviso de direitos impresso): voz e piano em fá maior, 4/4, 2 estrofes ("Poesia de Osorio Duque Estrada"). **Só a linha de canto foi transcrita**, nunca o piano. Conferido: o scan de 1922 (IMSLP #781816, F-Pn, 30 páginas) e o **Anexo 7 oficial** (PDF "Anl5700-71.pdf", pp. 61-67 do arquivo; baixado de planalto.gov.br/ccivil_03/leis/1970-1979/anexo/Anl5700-71.pdf).

## Comparação com o Anexo 7 oficial

A comparação foi **visual** (compasso a compasso, estrutura e contorno melódico; alturas conferidas por detecção de cabeças de nota no Almanack, e lidas a olho no Anexo, de qualidade litográfica baixa). Resultado:

- **Tonalidade/compasso:** Anexo 7 e Almanack em **fá maior (1 bemol), 4/4**; o art. 24 II manda **si bemol** só para execução **instrumental**; não foi transposto (o app já transpõe).
- **Estrutura e alturas:** as 4 primeiras frases, "Se o penhor...", "Conseguimos...", "Em teu seio...", "Desafia...", o refrão e os versos da 3ª e 4ª estrofes do poema (Brasil...; Gigante...) coincidiram nos trechos conferidos (c. 1-3 e 18-20 lidos nota a nota no Anexo; o resto por contorno e ritmo).
- **Divergência 1 (ritmo):** no Almanack, o compasso de "-da-de" traz uma figuração que **não soma 4 tempos** na leitura direta (A4 semínima, D5 ligada, D5 pontuada, C5 e Bb colcheias); o Anexo 7 mostra **A4 semínima + D5 mínima** (+ C5 e Bb colcheias). Adotado o do Anexo.
- **Divergência 2 (letra/grafia):** o Almanack usa a letra anterior a 1922 em alguns versos (por exemplo "Pelo amor"); a letra aqui é a de 1922 (Anexo 6/Decreto 15.671: "Em teu seio, ó Liberdade", "Dos filhos deste solo és mãe gentil"). A grafia está modernizada (o Anexo usa grafia de 1922: "Pátria", "Brasil" com s; os 2 textos usam "Brazil" na edição de 1913).
- **Divergência 3 (final):** o Almanack escreve, no fim, "Pátria amada" com uma **tercina** (c'4~c'12 d'12 e'12); o gerador **não lê tercinas** (`\tuplet`), então o `.ly` usa **c'4 d'8 e'8** (a duração total e as alturas coincidem; só o ritmo da tercina foi simplificado). Isso **muda um pouco o ritmo** frente ao Anexo.
- **Divergência 4 (2ª estrofe):** o Almanack escreve a 2ª estrofe numa pauta à parte (1 por 1) com a **mesma melodia**; a 2ª estrofe aqui usa as mesmas notas, e o `+` junta elisões ("do+Ipiranga", "e+o", "que+um"). A abertura "2ª estrofe" do Almanack traz 2 compassos de pausa; não entram na melodia.
- **Não conferido:** a casa 1/2 e o "D.C." do Almanack: o `.ly` escreve a melodia **uma vez** (1 passada), como o art. 24 IV pede (sem repetição). A 2ª estrofe do poema é cantada na mesma melodia; o app a alinha às mesmas notas.
- **Anexos 3 a 5** (piano/banda) não foram usados.

## Dúvidas de transcrição (nota a nota)

Os compassos abaixo são os do \`.ly\` (anacruse = 0; a numeração é aproximada). Nada foi ouvido: só renderizado (Verovio) e comparado com a imagem.

- **Compasso de "-da-de" (c. 10-11):** durações do Almanack não fecham; adotado o do Anexo 7 (A4 semínima + D5 mínima, depois C5 e Bb colcheias). **Dúvida média.**
- **"Ó Pátria amada, idolatrada" (c. 17):** as oito colcheias em saltos (Bb C E G Bb C E G) têm as cabeças baixas fora da pauta, o que dificulta a leitura; alturas por detecção, **dúvida média**; confira ouvindo.
- **Acidentes** (si natural, fá#, sol#, dó#, ré natural nas casas cromáticas): lidos um a um no Almanack e renderizados; os bequadros de "B natural" nas frases 1, 3 e 4 conferem com o Anexo. **Dúvida baixa.**
- **"Gigante pela própria natureza"** (c. 25-30): ligaduras de prolongamento (F4 a Bb4 e G4 a C5) lidas como semínima pontuada ligada a colcheia; escritas como **notas separadas** (\`f'4.( bes'8)\`, ligadura de expressão), não de prolongamento. **Dúvida baixa.**
- **"Terra adorada ... Pátria amada" (c. 33-38):** as colcheias e pausas de semicolcheia conferem pela contagem de tempos; o fim "Pátria amada" tem **tercina** na fonte (divergência 3).
- **Letra, 2ª estrofe:** as elisões ("Deitado+eternamente", "Ful-guras+ó") são **decisão editorial** (a fonte não alinha todas); o número de marcas por estrofe confere com as notas (o gerador recusa o contrário).
- Compasso/andamento do **\`.ly\`** não leem fermatas, dinâmicas, "cresc." nem ligaduras de frase (sem som).

## Escolhas editoriais

- **Uma voz** (`vozes_ly: ["Melodia"]`, nome de voz "Soprano" no hinário gerado), 4/4, fá maior, andamento 120 (art. 24 I). 215 notas; 38 compassos (com anacruse).
- Letra: 2 estrofes, texto oficial de 1922 (Anexo 6 e 7). Título "Hino Nacional Brasileiro"; `titulos` es "Himno Nacional Brasileño" (tradução do título).
- O "risco" proposto é **médio**; a ficha não esconde que a comparação com o Anexo é visual e parcial.

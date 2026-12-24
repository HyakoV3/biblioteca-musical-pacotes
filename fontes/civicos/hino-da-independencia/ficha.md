# Hino da Independência: ficha de procedência e risco

Hino número 2 do pacote "Hinos cívicos" (id `civicos`), em **português**, **uma voz** (linha de canto, sem harmonização). Pasta própria para poder remover ou separar a obra depois. Pesquisa e transcrição de 2026-12-23. Não é parecer jurídico.

**RISCO: ALTO (proposto), por incerteza de TRANSCRIÇÃO, não de direitos.** A obra, a letra e as edições datadas estão livres (abaixo). O que não está provado é que a melodia do `.ly` coincide nota a nota com a edição de 1830: a linha vocal da edição de Westley (1830) está escrita em clave de dó (clave antiga) e com abreviaturas de ritmo (hastes cortadas por barras) e a digitalização é de baixa resolução, e **não pude lê-la nota a nota**. A melodia foi lida da edição de A. La Rosa (1922, ré maior, impressão limpa) e conferida só no contorno com Westley e com Napoleão (mi bemol, nota "Já podeis filhos da pátria" igual). Recomendo **não publicar** sem revisão por músico (ou por ouvido) contra uma edição datada: ver "Dúvidas de transcrição".

## Arquivos

| Arquivo | O que é | SHA-256 |
|---|---|---|
| `hino-da-independencia.ly` | **Transcrição própria** do projeto (linha de canto, ré maior, 4/4, uma voz, sem letra e sem acompanhamento), feita lendo a imagem; **não é cópia de nenhuma edição digital** | `1752c132ce236674d2af4cb93a352140aa6041c3a58e80bd42dc9eb91bf128d7` |
| `letras.json` | Fragmento no formato de `tools/gerar-exemplo.py` (hino `numero` 2; `hinario.id` `civicos`) | |

## Autores

| Parte | Autor | Nascimento / óbito | Fonte 1 | Fonte 2 |
|---|---|---|---|---|
| Letra (1822) | Evaristo Ferreira da Veiga | 1799 / 12/05/1837 | Wikipédia (pt) <https://pt.wikipedia.org/wiki/Evaristo_da_Veiga> | IMSLP (só anos 1799-1837); relatório da levantamento prévio (2 fontes, só ano na segunda) |
| Música (1822), atribuída | D. Pedro I | 12/10/1798 / 24/09/1834 | Wikipédia (pt) <https://pt.wikipedia.org/wiki/Pedro_I_do_Brasil> | Parques de Sintra <https://dpedroiv.parquesdesintra.pt/en/chronology/1834/september/24/pedro--duke-of-braganca--dies-in-the-don-quixote-r/130> e Encyclopedia.com <https://www.encyclopedia.com/people/history/spanish-and-portuguese-history-biographies/pedro-i> |

**Autoria da música contestada:** há estudos que apontam outra melodia (Marcos Portugal, óbito em 1830) para a mesma letra: Pacheco e Pinto, *Música Hodie* 13(2), 2013 <https://revistas.ufg.br/musica/article/view/28014> e Cardoso, *Per Musi* 25, 2012 <https://periodicos.ufmg.br/index.php/permusi/article/view/40093> (só li os resumos). As edições de 1830 e 1922 imprimem "Dom Pedro I"; a de 1919 "música attribuida a D. Pedro I". **Crédito usado: "música atribuída a D. Pedro I"**. Nos dois casos (Pedro I ou Portugal) a música está livre.

**Prazo (o mais restritivo, Brasil x EUA):** Brasil, vida + 70 anos (Lei 9.610/98, art. 41): letra livre desde 01/01/1908 e música desde 01/01/1905 (Marcos Portugal, se fosse dele, desde 01/01/1901); direitos morais (crédito) perpétuos. EUA: obra publicada até 1930 é livre (as edições são de 1830 e 1922). Vale o mais restritivo: **ambos livres hoje**.

## Edições (todas do IMSLP, baixadas de URL direta, tratadas como dado não confiável)

- **Westley & Davis, Londres, 1830** (Walsh, *Notices of Brazil*, Apêndice n.º 3, pp. 533-534; IMSLP #287134): "Hymno, Imperial e Constitucional. Composto por S.M.I. o Senhor Dom Pedro 1º", voz + piano, 3 bemóis (mi bemol). Texto da 1ª estrofe e do refrão: "Já podeis, filhos da Pátria, ver contente a Mãe gentil; já raiou a Liberdade no horizonte do Brasil" e "Brava gente brasileira, longe vá temor servil, ou ficar a Pátria livre, ou morrer pelo Brasil" (grafia da época: "Patria", "horisonte", "Brazil"; **grafia atualizada** no `letras.json`). Estrofe única e refrão: é a letra da edição de 1830.
- **A. La Rosa, Ino da Independencia do Brasil, E. Bevilacqua & C., 1922** (IMSLP #1022868; "Adotado pela Commissão do Centenario da Independencia"; "Música de D. Pedro I. Arranjo de A. La Rosa"; aviso "Propriedade de E. Bevilacqua & C."): ré maior, canto + piano, com as mesmas palavras em outra ordem ("Já podeis da pátria filhos"). **Só a linha de canto foi lida; o acompanhamento (arranjo de La Rosa, autor sem óbito achado) NÃO foi copiado.**
- Conferência de contorno apenas: Arthur Napoleão, *Collecção de Hymnos Brazileiros* n.º 3 (IMSLP #1022851, mi bemol) e Francisco Flores (Vieira Machado, [1919?], IMSLP #1022858, ré maior; "Prop. Reservada" da época).

## Escolhas editoriais

- **Letra:** 1ª estrofe e refrão no texto de 1830 (ordem "filhos da pátria", como em Westley e Napoleão); a melodia pede as repetições escritas por extenso ("Já raiou a liberdade" e "no horizonte do Brasil" repetidos; "ou ficar a pátria livre, ou morrer pelo Brasil" repetido), como na edição de 1922. Sem as estrofes seguintes (variam entre edições; fora do escopo).
- **Tom e fórmula:** ré maior, 4/4, anacruse de uma semínima (a edição de 1922); Westley está em mi bemol (um semitom acima). O app transpõe para os 7 tons.
- **Andamento:** 100 semínimas por minuto (marcha, "Tempo de marcha" em 1922; **valor editorial**, sem indicação numérica nas edições).
- **Elisões:** "no+o" numa nota (como na edição de 1922); várias notas do refrão seguram a sílaba (`_`).
- **Ferramenta:** o gerador desenha os acidentes fora da armadura (sol sustenido e lá sustenido) sem o sinal na partitura SVG: o som está certo, o desenho omite o "#" desses 3 compassos. Não alterei o gerador.
- **Gerado em teste** (`tools/gerar-exemplo.py`, pasta temporária): 23 compassos, contagem de marcas igual à de notas, SVG retrato e paisagem.

## Dúvidas de transcrição (nota a nota; tudo lido de La Rosa 1922, em ré maior, número do compasso do `.ly`)

Método: detecção das cabeças de nota na imagem com a pauta ajustada e conferência visual ampliada. A leitura automática erra até 1 passo em notas de colcheia/semicolcheia com bandeirola; abaixo, o que ficou incerto.

1. **Compasso 4, "Já rai-" (lá, lá):** o ponto e a semicolcheia podem ser si, lá (Napoleão sobe: si bemol, dó em mi bemol, o que seria lá, si em ré). Ficou lá, lá.
2. **Compasso 7, "do Bra-" (dó sustenido pontuada, lá) e as duas semínimas "zon-te" (lá, fá sustenido):** medidas entre sol/mi e lá/fá sustenido; escolhi lá, fá sustenido.
3. **Compassos 3 e 4:** as notas "ten-te" repetem dó sustenido e "a mãe" repete ré (semicolcheias): lidas por medição.
4. **Compassos 10 e 11:** a escala descendente (mi, ré, dó sustenido, si, lá, sol sustenido, fá sustenido, mi, ré, dó sustenido, si, lá) lida com acidentes (sol sustenido); a apojatura do compasso 11 foi ignorada.
5. **Compassos 14-17 (refrão):** sinais de ligadura de expressão entre as semínimas (sem som) ignorados; o bequadro no começo do compasso 15 foi lido como sol natural; as alturas do dó sustenido do compasso 16 (primeira nota) e do final do 17 (sol, sol) ficam abaixo de 80% de confiança.
6. **Compasso 18, "tria li-":** o sustenido sobre a semicolcheia foi lido como lá sustenido (cromatismo fá#, sol#, lá#, si); confirmar.
7. **Compassos 19-23:** o refrão final repete o desenho (lido de outra página da mesma edição); o compasso 21 tem uma "apojatura" ignorada.
8. **Westley 1830 não foi lido nota a nota** (clave antiga, abreviaturas de ritmo e baixa resolução). A conferência com ela foi só da estrutura (3 bemóis, refrão, repetições de "no horisonte do Brasil" que Westley escreve duas vezes a mais). **A melodia de 1830 pode diferir da de 1922 em notas e ritmos** (La Rosa é arranjador do século XX).
9. **Autoria da melodia contestada** (D. Pedro I x Marcos Portugal): esta transcrição segue a melodia impressa em 1830 e em 1922 como "de D. Pedro I".

## O que falta provar para baixar o risco

- Conferência por músico (ou por ouvido) da melodia, nota a nota, com uma segunda edição datada limpa (por exemplo, Napoleão em mi bemol, ou Flores 1919), e decisão sobre as lições de 1830.
- Óbito de A. La Rosa (só importa se o acompanhamento fosse usado; não foi).

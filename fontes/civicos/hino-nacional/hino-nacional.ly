% Hino Nacional Brasileiro: melodia em uníssono (UMA voz, sem harmonização), transcrição própria do projeto.
% Fonte da melodia: Almanack do Correio da Manhã, 1913, pp. 81-87 (IMSLP #781140), linha de canto; conferida com o Anexo 7 da Lei 5.700/1971.
% Fá maior, 4/4, semínima = 120 (art. 24, I, da Lei 5.700). Alturas e durações lidas da imagem; ver ficha.md ("Dúvidas de transcrição").
\version "2.24.0"

Melodia = {
  \time 4/4
  \key f \major
  \partial 4
  c'4 |
  % Ouviram do Ipiranga as margens plácidas
  f'8. e'16 f'8. g'16 a'8. g'16 a'8. bes'16 |
  b'4. c''8 f'4 c'4 |
  % De um povo heroico o brado retumbante
  f'8. e'16 g'8. f'16 a'8. g'16 bes'8. a'16 |
  fis'4 g'4 r4 c'4 |
  % E o sol da Liberdade, em raios fúlgidos
  g'8. fis'16 g'8. a'16 bes'8. a'16 bes'8. c''16 |
  cis''4. d''8 g'4 c'4 |
  % Brilhou no céu da Pátria nesse instante
  g'8. fis'16 a'8. g'16 bes'8. a'16 c''8. bes'16 |
  gis'4 a'4 r4 a'8. a'16 |
  % Se o penhor dessa igualdade
  bes'4 a'2 bes'8. a'16 |
  a'4 d''2 c''8 bes'8 |
  % Conseguimos conquistar com braço forte
  bes'8 a'8 a'8 g'8 g'8 f'8 f'8 e'8 |
  e'4 d'4 r4 g'8. g'16 |
  % Em teu seio, ó Liberdade
  a'4 g'4 g'4 a'8. g'16 |
  g'4 c''2 b'8 a'8 |
  % Desafia o nosso peito à própria morte
  a'8 g'8 g'8 f'8 f'8 e'8 e'8 d'8 |
  c'4 c'4 r8 c'8 e'8 g'8 |
  % Ó Pátria amada, idolatrada, salve! salve!
  bes'8 c'8 e'8 g'8 bes'8 c'8 e'8 g'8 |
  bes'2 bes'4 c'4 |
  % Brasil, um sonho intenso, um raio vívido
  f'8. e'16 f'8. g'16 a'8. g'16 a'8. bes'16 |
  b'4. c''8 f'4 c'4 |
  % De amor e de esperança à terra desce
  f'8. e'16 g'8. f'16 a'8. g'16 bes'8. a'16 |
  fis'4 g'4 r4 c'4 |
  % Se em teu formoso céu, risonho e límpido
  g'8. fis'16 g'8. a'16 bes'8. a'16 bes'8. c''16 |
  cis''4. d''8 g'4 c'4 |
  % A imagem do Cruzeiro resplandece
  g'8. fis'16 a'8. g'16 bes'8. a'16 c''8. bes'16 |
  gis'4 a'4 r4 r8. f'16 |
  % Gigante pela própria natureza
  g'8. f'16 e'8. f'16 e'8. f'16 g'8. f'16 |
  f'4.( bes'8) bes'4 r8. g'16 |
  % És belo, és forte, impávido colosso
  a'8. g'16 fis'8. g'16 fis'8. g'16 a'8. g'16 |
  g'4.( c''8) c''4 r8. a'16 |
  % E o teu futuro espelha essa grandeza
  bes'8. a'16 gis'8. a'16 gis'8. a'16 bes'8. a'16 |
  a'2 d''8 c''8 bes'8 g'8 |
  % Terra adorada, entre outras mil, és tu, Brasil, ó Pátria amada!
  g'4 f'4 r8 e'8 f'8 g'8 |
  bes'8 a'8 e'8 f'8 cis'8 d'8 bes'8 g'8 |
  g'4 f'4 r8. g'16 a'8 bes'8 |
  % Dos filhos deste solo és mãe gentil, Pátria amada, Brasil!
  b'8 c''8 a'8 f'8 d'4. b'8 |
  a'4 f'8. d'16 c'4 d'8 e'8 |   % tercina (c'4~c'12 d'12 e'12 na fonte) simplificada: o gerador não lê \tuplet
  f'2 r2 \bar "|."
}

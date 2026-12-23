% Veni, Veni, Emmanuel (O Come, O Come, Emmanuel). Transcrição própria do projeto Biblioteca Musical, em tonalidade de sol maior, 4/4, 4 vozes.
% Origem: a página 3 (hino 1, "Veni, Veni, Emmanuel", Advent) do *Common Service Book of the Lutheran Church* (United Lutheran Church in America, Filadélfia, 1917),
%   exemplar do Internet Archive: https://archive.org/details/commonservicebo00unit (imagem n318).
% As notas foram tiradas do arquivo ABC do Open Hymnal (declarado domínio público; fonte citada por ele: esse mesmo hino de 1917) por uma conversão programática,
% e conferidas contra a imagem da página (estrutura, refrão, a nota do baixo do compasso 2 e o final "G." do refrão). Ver fontes/tradicionais/veni-emmanuel/ficha.md.
% NÃO é cópia do arquivo do Mutopia ("Veni Emmanuel (hymntune)", id 1300): aquele arquivo está escrito em colcheias (o dobro) e perde 2 tempos no final do refrão.
% Melodia: cantochão francês (processional do séc. XV), harmonização da edição de 1917 (não creditada na página). Letra: John Mason Neale (1818-1866), 1851/1861.
% Só o subconjunto de LilyPond que tools/gerar-exemplo.py lê: quatro variáveis (Soprano, Alto, Tenor, Bass), sem polifonia nem macros.
\version "2.18.2"

\header {
	title = "Veni, Veni, Emmanuel"
	composer = "Melodia: cantochão francês (séc. XV); harmonização da edição de 1917"
	poet = "John Mason Neale (1818-1866)"
	copyright = "Transcrição do projeto, a partir de uma edição de 1917 (harmonização tratada como anônima, risco B); ver ficha.md"
}

Soprano = {
	\time 4/4 \key g \major \partial 4
	e'4 |
	g'4 b'4 b'4 b'4 |
	a'4 c''4 b'4 a'4 |
	g'2. a'4 |
	b'4 g'4 e'4 g'4 |
	a'4 fis'4 e'4 d'4 |
	e'2. a'4 |
	a'4 e'4 e'4 fis'4 |
	g'2 fis'4 e'4 |
	d'2. g'4 |
	a'4 b'4 b'4 b'4 |
	a'4 c''4 b'4 a'4 |
	g'2. d''4 |
	d''2. b'4 |
	b'2. b'4 |
	a'4 c''4 b'4 a'4 |
	g'2. a'4 |
	b'4 g'4 e'4 g'4 |
	a'4 fis'4 e'4 d'4 |
	e'2. |
}

Alto = {
	\time 4/4 \key g \major
	e'4 |
	e'4 b4 d'4 g'4 |
	g'2. fis'4 |
	d'2. d'4 |
	d'4 d'4 c'4 d'4 |
	e'4 c'4 b4 b4 |
	b2. e'8 d'8 |
	c'4 a4 e'4 dis'4 |
	e'4 d'4 d'4 cis'4 |
	d'2. b4 |
	d'4 d'4 d'4 g'4 |
	g'2. fis'4 |
	g'2. g'4 |
	fis'2. g'4 |
	fis'2. g'4 |
	g'2. fis'4 |
	g'2. fis'4 |
	g'4 d'4 c'4 d'4 |
	e'4 c'4 b4 b4 |
	b2. |
}

Tenor = {
	\time 4/4 \key g \major
	g4 |
	b4 fis4 g4 d'4 |
	e'2 d'4 c'4 |
	b2. fis4 |
	g4 g4 g4 b4 |
	a2 g4 fis4 |
	g2. a4 |
	a4 c'4 b4 a4 |
	g2 a4 g4 |
	fis2. g4 |
	fis4 fis4 g4 d'4 |
	e'2 d'4 c'4 |
	b2. b4 |
	a2. e'4 |
	d'2. d'4 |
	e'2 d'4 c'4 |
	b2. d'4 |
	d'4 g4 g4 b4 |
	a2 g4 fis4 |
	g2. |
}

Bass = {
	\time 4/4 \key g \major
	e4 |
	e4 d4 b,4 g,4 |
	c4 a,4 b,4 d4 |
	g2. d4 |
	g,4 b,4 c4 b,4 |
	c4 a,4 b,4 b,4 |
	e2. c8 b,8 |
	a,4 a4 g4 fis4 |
	e4 b,4 a,4 a,4 |
	d2. e4 |
	d4 b,4 g,4 b,4 |
	c4 a,4 b,4 d4 |
	g,2. g4 |
	d2. e4 |
	b,2. g,4 |
	c4 a,4 b,4 d4 |
	e2. d4 |
	g,4 b,4 c4 b,4 |
	c4 a,4 b,4 b,4 |
	e2. |
}

\score {
	\context GrandStaff <<
		\context Staff = upper <<
			\partcombine \Soprano \Alto
		>>
		\context Staff = lower <<
			\clef bass
			\partcombine \Tenor \Bass
		>>
	>>
	\layout { }
	\midi { }
}

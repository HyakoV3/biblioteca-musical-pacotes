% Nearer, My God, to Thee (tune "Bethany"). Transcrição própria do projeto Biblioteca Musical, em sol maior, 6/4, 4 vozes.
% Origem: a página 244 (hino 989, "Nearer, my God, to Thee", tune BETHANY 6s & 4s) de *The Sabbath Hymn and Tune Book*, ed. Lowell Mason, Mason Brothers, Nova York, 1859,
%   exemplar do Internet Archive: https://archive.org/details/sabbtune00maso (imagem n249).
% As notas foram tiradas do arquivo ABC do Open Hymnal (declarado domínio público; fonte citada por ele: essa mesma página de 1859) por uma conversão programática
% e conferidas contra a imagem da página (estrutura de 16 compassos, tom, fôrma da letra e o repique "Nearer, my God, to thee"); não foi conferida nota a nota. Ver fontes/tradicionais/nearer-my-god-to-thee/ficha.md.
% NÃO é cópia de arquivo do Mutopia Project (o Mutopia não tem esta peça). Melodia e harmonização: Lowell Mason (1792-1872), "Bethany", 1856, harmonização da edição de 1859. Letra: Sarah Flower Adams (1805-1848), 1841.
% Só o subconjunto de LilyPond que tools/gerar-exemplo.py lê: quatro variáveis (Soprano, Alto, Tenor, Bass), sem polifonia nem macros.
\version "2.18.2"

\header {
	title = "Nearer, My God, to Thee (Bethany)"
	composer = "Lowell Mason (1792-1872), 1856, harmonização da edição de 1859"
	poet = "Sarah Flower Adams (1805-1848)"
	copyright = "Transcrição do projeto, a partir de uma edição de 1859 (Lowell Mason, risco B); ver ficha.md"
}

Soprano = {
	\time 6/4 \key g \major
	b'2. a'2 g'4 |
	g'2 e'4 e'2. |
	d'2. g'2 b'4 |
	a'2.~ a'2 r4 |
	b'2. a'2 g'4 |
	g'2 e'4 e'2. |
	d'2 g'4 fis'2 a'4 |
	g'2.~ g'2 r4 |
	d''2. e''2 d''4 |
	d''2 b'4 d''2. |
	d''2. e''2 d''4 |
	d''2 b'4 a'2. |
	b'2. a'2 g'4 |
	g'2 e'4 e'2. |
	d'2 g'4 fis'2 a'4 |
	g'2.~ g'2 r4 |
}

Alto = {
	\time 6/4 \key g \major
	d'2. c'2 b4 |
	e'2 c'4 c'2. |
	d'2. d'2 d'4 |
	d'2.~ d'2 r4 |
	d'2. c'2 b4 |
	e'2 c'4 c'2. |
	b2 d'4 d'2 d'4 |
	d'2.~ d'2 r4 |
	g'2. g'2 g'4 |
	g'2 g'4 g'2. |
	g'2. g'2 g'4 |
	d'2 d'4 d'2. |
	d'2. c'2 b4 |
	e'2 c'4 c'2. |
	b2 d'4 d'2 d'4 |
	d'2.~ d'2 r4 |
}

Tenor = {
	\time 6/4 \key g \major
	g2. fis2 g4 |
	c'2 g4 g2. |
	b2. g2 g4 |
	fis2.~ fis2 r4 |
	g2. fis2 g4 |
	c'2 g4 g2. |
	g2 b4 a2 c'4 |
	b2.~ b2 r4 |
	b2. c'2 b4 |
	b2 g4 b2. |
	b2. c'2 b4 |
	a2 g4 fis2. |
	g2. fis2 g4 |
	c'2 g4 g2. |
	g2 b4 a2 c'4 |
	b2.~ b2 r4 |
}

Bass = {
	\time 6/4 \key g \major
	g2. d2 e4 |
	c2 c4 c2. |
	g,2. b,2 g,4 |
	d2.~ d2 r4 |
	g2. d2 e4 |
	c2 c4 c2. |
	d2. d2 d4 |
	g,2.~ g,2 r4 |
	g2. g2 g4 |
	g2 g4 g2. |
	g2. c2 g4 |
	fis2 g4 d2. |
	g2. d2 e4 |
	c2 e4 c2. |
	d2. d2 d4 |
	g,2.~ g,2 r4 |
}

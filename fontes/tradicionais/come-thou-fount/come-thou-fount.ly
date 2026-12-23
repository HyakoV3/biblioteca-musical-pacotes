% Come, Thou Fount of Every Blessing (tune "Nettleton"). Transcrição própria do projeto Biblioteca Musical, em mi bemol maior, 3/4, 4 vozes.
% Origem: o hino 256 (NETTLETON 8787 D) de *The Evangelical Hymnal* (Evangelical Synod of North America, St. Louis, 1921), página 189 do volume; exemplar do Internet Archive:
%   https://archive.org/details/evangelicalhymna00evan (imagem n218).
% As notas foram tiradas do arquivo ABC do Open Hymnal (declarado domínio público; fonte citada por ele: esse mesmo hino de 1921) por uma conversão programática
% e conferidas contra a imagem da página só em estrutura (tom, compasso, melodia por frase, letra); não foi conferida nota a nota. Ver fontes/tradicionais/come-thou-fount/ficha.md.
% NÃO é cópia do arquivo do Mutopia ("Netteton (hymntune)", id 1282): a melodia é a mesma, mas as vozes internas e o baixo diferem do ABC em várias notas.
% Melodia "Nettleton": publicada por John Wyeth (1770-1858) em 1813, atribuída a Asahel Nettleton (1783-1844) na edição de 1921. Letra: Robert Robinson (1735-1790), 1758. O "Amen" final da página não foi transcrito.
% Só o subconjunto de LilyPond que tools/gerar-exemplo.py lê: quatro variáveis (Soprano, Alto, Tenor, Bass), sem polifonia nem macros.
\version "2.18.2"

\header {
	title = "Come, Thou Fount of Every Blessing (Nettleton)"
	composer = "Melodia "Nettleton": John Wyeth (1770-1858), 1813; atribuída a Asahel Nettleton (1783-1844)"
	poet = "Robert Robinson (1735-1790), 1758"
	copyright = "Transcrição do projeto, a partir de uma edição de 1921 (risco B); ver ficha.md"
}

Soprano = {
	\time 3/4 \key ees \major \partial 4
	g'8 f'8 |
	ees'4 ees'4 g'8 bes'8 |
	f'4 f'4 g'8 bes'8 |
	c''4 bes'4 g'8 f'8 |
	ees'2 g'8 f'8 |
	ees'4 ees'4 g'8 bes'8 |
	f'4 f'4 g'8 bes'8 |
	c''4 bes'4 g'8 f'8 |
	ees'2 bes'8 c''16 d''16 |
	ees''4 d''4 c''8 bes'8 |
	c''8 bes'8 g'4 bes'8 c''16 d''16 |
	ees''4 d''4 c''8 bes'8 |
	ees''2 g'8 f'8 |
	ees'4 ees'4 g'8 bes'8 |
	f'4 f'4 g'8 bes'8 |
	c''4 bes'4 g'8 f'8 |
	ees'2 |
}

Alto = {
	\time 3/4 \key ees \major
	ees'8 d'8 |
	ees'4 ees'4 ees'8 ees'8 |
	d'4 d'4 ees'8 ees'8 |
	ees'4 ees'4 ees'8 d'8 |
	ees'2 ees'8 d'8 |
	ees'4 ees'4 ees'8 ees'8 |
	d'4 d'4 ees'8 ees'8 |
	ees'4 ees'4 ees'8 d'8 |
	ees'2 ees'8 aes'8 |
	g'4 bes'4 aes'8 g'8 |
	ees'4 ees'4 g'8 f'8 |
	ees'4 bes'4 aes'8 f'8 |
	g'2 ees'8 d'8 |
	ees'4 ees'4 ees'8 ees'8 |
	d'4 d'4 ees'8 ees'8 |
	ees'4 ees'4 ees'8 d'8 |
	ees'2 |
}

Tenor = {
	\time 3/4 \key ees \major
	bes8 aes8 |
	g4 g4 bes8 bes8 |
	bes4 bes4 bes8 g8 |
	aes4 g4 bes8 aes8 |
	g2 bes8 aes8 |
	g4 g4 bes8 bes8 |
	bes4 bes4 bes8 g8 |
	aes4 g4 bes8 aes8 |
	g2 bes8 aes8 |
	bes4 g4 aes8 bes8 |
	aes8 bes8 bes4 bes8 f8 |
	g4 bes4 ees'8 d'8 |
	ees'2 bes8 aes8 |
	g4 g4 bes8 bes8 |
	bes4 bes4 bes8 g8 |
	aes4 g4 bes8 aes8 |
	g2 |
}

Bass = {
	\time 3/4 \key ees \major
	ees8 ees8 |
	ees4 ees4 ees8 g,8 |
	bes,4 bes,4 ees8 ees8 |
	aes4 ees4 bes,8 bes,8 |
	ees2 ees8 ees8 |
	ees4 ees4 ees8 g,8 |
	bes,4 bes,4 ees8 ees8 |
	aes4 ees4 bes,8 bes,8 |
	ees2 g8 f8 |
	ees4 ees4 ees8 ees8 |
	aes8 g8 ees4 ees8 d8 |
	c4 g4 aes8 bes8 |
	ees2 ees8 ees8 |
	ees4 ees4 ees8 g,8 |
	bes,4 bes,4 ees8 ees8 |
	aes4 ees4 bes,8 bes,8 |
	ees2 |
}

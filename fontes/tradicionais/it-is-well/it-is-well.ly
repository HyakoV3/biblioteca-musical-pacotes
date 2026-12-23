% It Is Well With My Soul (tune "Ville du Havre"). Transcrição própria do projeto Biblioteca Musical, em ré bemol maior, 4/4, 4 vozes, com o refrão.
% Origem: o hino 208 de *The Evangelical Hymnal* (Evangelical Synod of North America, St. Louis, 1921), página 152 do volume; exemplar do Internet Archive:
%   https://archive.org/details/evangelicalhymna00evan (imagem n181). A página traz o aviso "Copyright, 1918, by The John Church Co. Used by per." (ver a ficha).
% As notas foram tiradas do arquivo ABC do Open Hymnal (declarado domínio público; fonte citada por ele: esse mesmo hino de 1921) por uma conversão programática
% e conferidas contra a imagem da página só em estrutura (refrão, tom, compasso, letra); não foi conferida nota a nota. Ver fontes/tradicionais/it-is-well/ficha.md.
% NÃO é cópia do arquivo do Mutopia ("Ville de Havre (hymntune)", id 1301), que difere do ABC em algumas notas do alto e do tenor e no tempo do refrão.
% Melodia: Philip P. Bliss (1838-1876), 1876. Letra: Horatio G. Spafford (1828-1888), 1873. A fermata do refrão não foi transcrita.
% Só o subconjunto de LilyPond que tools/gerar-exemplo.py lê: quatro variáveis (Soprano, Alto, Tenor, Bass), sem polifonia nem macros.
\version "2.18.2"

\header {
	title = "It Is Well With My Soul (Ville du Havre)"
	composer = "Philip P. Bliss (1838-1876), 1876"
	poet = "Horatio G. Spafford (1828-1888)"
	copyright = "Transcrição do projeto, a partir de uma edição de 1921 (risco B); ver ficha.md"
}

Soprano = {
	\time 4/4 \key des \major \partial 4
	aes'4 |
	aes'2 ges'4 f'4 |
	f'2 ees'4 f'4 |
	ges'4 bes'4 aes'4 ges'4 |
	f'2. aes'4 |
	des''2 c''4 bes'4 |
	bes'2 aes'4 g'4 |
	aes'2. aes'4 |
	des''2 des''4 c''4 |
	bes'2 bes'4 bes'4 |
	ees''2 ees''4 des''4 |
	c''2 bes'4 aes'4 |
	des''2 des''4 des''4 |
	des''2 c''4. des''8 |
	des''2 aes'4 aes'4 |
	aes'1~ |
	aes'2 aes'4 aes'4 |
	aes'1~ |
	aes'2 f'4 aes'4 |
	bes'2 bes'4 des''4 |
	des''2 c''4. des''8 |
	des''2. |
}

Alto = {
	\time 4/4 \key des \major
	f'4 |
	f'2 ees'4 des'4 |
	des'2 c'4 des'4 |
	c'2 c'4 ees'4 |
	des'2. f'4 |
	f'2 ees'4 des'4 |
	f'2 ees'4 ees'4 |
	ees'2. ges'4 |
	f'2 f'4 aes'4 |
	ges'2 bes'4 aes'4 |
	g'2 g'4 g'4 |
	aes'2 aes'4 aes'4 |
	aes'2 des'4 des'4 |
	f'2 ees'4. f'8 |
	f'2 r2 |
	r2 f'4 f'4 |
	ees'2 r2 |
	r2 ees'4 ges'4 |
	f'2 des'4 f'4 |
	ges'2 ges'4 ges'4 |
	f'2 ees'4. f'8 |
	f'2. |
}

Tenor = {
	\time 4/4 \key des \major
	aes4 |
	aes2 aes4 aes4 |
	aes2 aes4 aes4 |
	aes2 aes4 c'4 |
	des'2. aes4 |
	bes2 a4 bes4 |
	des'2 c'4 bes4 |
	c'2. c'4 |
	des'2 des'4 des'4 |
	des'2 des'4 d'4 |
	ees'2 ees'4 ees'4 |
	ees'2 des'4 c'4 |
	des'2 aes4 bes4 |
	aes2 aes4. aes8 |
	aes2 r2 |
	r2 aes4 des'4 |
	c'2 r2 |
	r2 c'4 ees'4 |
	des'2 aes4 des'4 |
	des'2 des'4 bes4 |
	aes2 aes4. aes8 |
	aes2. |
}

Bass = {
	\time 4/4 \key des \major
	des4 |
	des2 des4 des8 f8 |
	aes2 ges4 f4 |
	ees2 aes,4 aes,4 |
	des2. des4 |
	bes,2 c4 des4 |
	des2 ees4 ees4 |
	aes,2. aes4 |
	des2 des4 f4 |
	ges2 ges4 f4 |
	ees2 ees4 ees4 |
	aes2 aes4 aes8 ges8 |
	f2 f4 ges4 |
	aes2 aes,4. aes,8 |
	des2 r2 |
	r2 des4 f4 |
	aes2 r2 |
	r2 aes,4 aes,4 |
	des2 des4 des4 |
	ges2 ges4 ges4 |
	aes2 aes,4. aes,8 |
	des2. |
}

# fontes/

Fontes de **domínio público** dos pacotes novos, uma pasta por pacote e uma subpasta por hino. Nada aqui é texto ou música sob direitos de terceiros (isso fica fora do Git, em `content/`, que é ignorado).

```
fontes/<pacote>/                     um pacote: `natal` ("Natal", faixa 2001 a 2999), `tradicionais` ("Hinos tradicionais", faixa 1001 a 1999) e `civicos` ("Hinos cívicos", faixa 3001 a 3999; hinos a UMA voz)
  letras.json                        o letras.json ÚNICO do pacote (gerado: tools/juntar-letras.py --pacote <pacote>)
  <hino>/ficha.md                    procedência: autores e óbitos, edição datada, SHA-256, licença/risco e o que falta provar
  <hino>/<arquivo>.ly                a partitura em LilyPond (SATB), fonte da música
  <hino>/letras.json                 FRAGMENTO com o hino (letra alinhada às notas do soprano); é a fonte de verdade da letra
```

Os números dos fragmentos são **locais** (1..N em cada pacote; o gerador soma o deslocamento da faixa). `natal`: 1 `silent-night`, 2 `adeste-fideles`, 3 `first-noel`, 4 `o-little-town`, 5 `veni-emmanuel`, 6 `what-child-is-this`, 7 `it-came-upon`, 8 `angels-from-the-realms`, 9 `away-in-a-manger`. `tradicionais`: 1 `abide-with-me`, 2 `mighty-fortress`, 3 `nearer-my-god-to-thee`, 4 `blessed-assurance`, 5 `come-thou-fount`. As fichas marcam o **risco B** aceito pelo responsável em 2026-12-22 (a obra é livre; falta provar uma peça, como o harmonizador); a lista da procedência está em `docs/licencas-de-terceiros.md`.

**Pendentes:** `fontes/<pacote>/_pendentes/<hino>/` guarda o hino que ficou de fora do pacote até a prova chegar (hoje: `tradicionais/_pendentes/it-is-well`). O `juntar-letras.py` só lê `fontes/<pacote>/<hino>/letras.json`, então a pasta é ignorada; a ficha segue sob `tools/conferir-repositorio.py` (SHA-256 do `.ly`). Voltar: `git mv` para `fontes/<pacote>/`, pôr o `numero` no fim da fila e rodar `juntar-letras.py --aplicar`. Enquanto nada foi publicado, a lista 1..N fecha o buraco (por isso `come-thou-fount` é o 5); depois de publicado, o número nunca é reaproveitado.

## Gerar o pacote localmente

1. Editar o fragmento do hino e rodar `python3 tools/juntar-letras.py --pacote <pacote> --aplicar` (sem `--aplicar` só simula; `--conferir` acusa o que está fora de dia).
2. Gerar o pacote numa pasta temporária (nada é publicado):

```
python3 tools/gerar-exemplo.py --fontes fontes/natal --saida <pasta temporária> --id natal --nome "Natal" --partituras --aplicar
```

O `gerar-exemplo.py` precisa do `cargo` (compila o conversor `tools/mscx2json`) e, para os SVG, do pacote Python `verovio` (versão fixada em `requirements.txt`). Os `.mscx` e o MusicXML intermediários vão para `<saida>/fontes/`. O resultado (`hinario.json` e `partituras/*.svg`) é aceito pelo leitor do app (conferido com o teste `arquivo_real_de_amostra_e_aceito`).

`fontes/exemplo/` guarda as fontes do **pacote de exemplo** que o app embute (5 hinos do Mutopia, com `letras.json` e os `.mscx`/`.musicxml` gerados); o pacote pronto fica no app. Ver `docs/pacote-de-exemplo.md`.

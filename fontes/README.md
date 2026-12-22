# fontes/

Fontes de **domínio público** dos pacotes novos, uma pasta por pacote e uma subpasta por hino. Nada aqui é texto ou música sob direitos de terceiros (isso fica fora do Git, em `content/`, que é ignorado).

```
fontes/tradicionais/                 pacote "Hinos tradicionais" (id `tradicionais`)
  letras.json                        o letras.json ÚNICO do pacote (gerado: tools/juntar-letras.py)
  <hino>/ficha.md                    procedência: autores e óbitos, edição datada, SHA-256, licença/risco e o que falta provar
  <hino>/<arquivo>.ly                a partitura em LilyPond (SATB), fonte da música
  <hino>/letras.json                 FRAGMENTO com o hino (letra alinhada às notas do soprano); é a fonte de verdade da letra
```

Hinos (número no pacote): 1 `silent-night`, 2 `abide-with-me`, 3 `adeste-fideles`, 4 `mighty-fortress`. As fichas marcam o **risco B** aceito pelo responsável em 2026-12-22 (a obra é livre; falta provar uma peça, como o harmonizador); a lista da procedência está em `docs/licencas-de-terceiros.md`.

## Gerar o pacote localmente

1. Editar o fragmento do hino e rodar `python3 tools/juntar-letras.py --aplicar` (sem `--aplicar` só simula; `--conferir` acusa o que está fora de dia).
2. Gerar o pacote numa pasta temporária (nada é publicado):

```
python3 tools/gerar-exemplo.py --fontes fontes/tradicionais --saida <pasta temporária> --id tradicionais --nome "Hinos tradicionais" --partituras --aplicar
```

O `gerar-exemplo.py` (com o conversor `mscx2json` e o pacote Python `verovio`) ainda mora no repositório do app e será movido para cá (I-72); até lá, rode-o de lá apontando `--fontes` para esta pasta. O resultado (`hinario.json` e `partituras/*.svg`) é aceito pelo leitor do app (conferido com o teste `arquivo_real_de_amostra_e_aceito`).

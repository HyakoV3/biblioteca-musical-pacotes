# Biblioteca Musical — pacotes

Pacotes opcionais baixados pelo app [Biblioteca Musical](https://github.com/HyakoV3/biblioteca-musical). Este repositório guarda os pacotes de **sons gravados**, o **hinário** e as **partituras**; o app confere o tamanho e o SHA-256 de cada arquivo antes de instalar.

## Sons gravados

`sons-<sha8>.zip` (anexo do Release): 16 arquivos `<instrumento>-mp3.js` (notas MIDI 30 a 86, MP3 mono a 80 kbps), renderizados do banco **GeneralUser GS v2.0.3** de S. Christian Collins, sem reverb nem coro. O banco permite uso livre, inclusive comercial, e a modificação e redistribuição do banco e do seu empacotamento; veja [`LICENSE-GeneralUser-GS.txt`](LICENSE-GeneralUser-GS.txt). Site do autor: <http://www.schristiancollins.com>.

Instrumentos: drawbar_organ, alto_sax, bassoon, clarinet, flute, oboe, recorder, tenor_sax, french_horn, trombone, trumpet, tuba, cello, contrabass, viola, violin.

Conferir o download: `sha256sum -c SHA256SUMS`.

## Hinário e partituras

Também são releases deste repositório (o app confere o tamanho e o SHA-256 de cada arquivo, que vêm no manifesto dele, antes de instalar):

- **Hinário:** `hinario-<sha8>.json` (formato em `docs/FORMATO.md` do app). O atual é `hinario-a9db801e` (486 hinos: os 480 do hinário e os coros 1 a 6, hinos 481 a 486); os anteriores (`hinario-24d768fa`, `hinario-309ef6c5`, `hinario-80e07f26`, `hinario-957980c0`, `hinario-64bef9b8`, `hinario-216d175c`, `hinario-b9921ba9`, `hinario-cd21951e`, `hinario-f86b9765`, `hinario-eca41c3f`) continuam publicados para as versões do app que ainda os baixam.
- **Partituras (SVG, um zip por tom):** as atuais, com os coros 1 a 6 (2026-12-08), são `partituras-c653fd27` (Dó), `partituras-re-5c2191b6`, `partituras-mib-2s-2e8a1932`, `partituras-fa-44799f94`, `partituras-sol-83960f36`, `partituras-la-11649642` e `partituras-sib-d68faf82`. As anteriores (a série de 2026-12-05: `partituras-749eef25`, `partituras-re-d6b04a16`, `partituras-mib-2s-a0bc817e`, `partituras-fa-0299ca5a`, `partituras-sol-4ba52065`, `partituras-la-a822edc0` e `partituras-sib-aa53fee7`; e a de antes: `partituras-fcb6ca0f`, `partituras-re-fefb918c`, `partituras-mib-2s-8e129ea7`, `partituras-fa-295e1430`, `partituras-sol-c2fe6100`, `partituras-la-e462f089` e `partituras-sib-b31cec3e`) continuam publicadas para as versões do app que ainda as baixam.

Cada release traz o SHA-256 do arquivo nas notas. Para conferir um download: `sha256sum <arquivo>` e comparar com o valor das notas. O nome de um arquivo publicado nunca é reaproveitado: conteúdo novo sai com nome novo (o início do SHA-256 vai no nome).

São transcrições de terceiros.

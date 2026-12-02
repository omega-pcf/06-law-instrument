# Author rounds

Each directory is one round of the manuscript as the author delivered it.
A round is committed exactly as received and is never edited in place: the
commit whose subject is `chore: add manuscript sources as received` returns
the delivered tree byte for byte, and the work of the repository happens on
top of it.

| round | delivery | contents |
| --- | --- | --- |
| `v1/` | `articlo1_original.zip`, archive dated 2026-12-01, sha256 `b75ca7bfa95d9978fc5395586155e8106ecf02b4267b124792b944fb48290967` | The manuscript in Spanish and in English — the English source was placed at the build path as `main.tex`, and the delivered PDFs stay here —, the extensive protocol, the OpenAlex queries with their results, and the coding corpus of both lines. |

`v1/datos/` is the round's own working corpus: scripts, queries, coded
samples, tables and the figures the analysis produced. It is the source of
the verification work that follows; nothing under it is imported by
`main.tex`.

# CIT-002 — Registry verification of the 199 records: the propagation wave's live pass and its 44 findings

| Field | Value |
|---|---|
| **id** | `CIT-002` |
| **title** | Registry verification of the 199 records: the propagation wave's live pass and its 44 findings |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |
| **repository** | `06-law-instrument` at the wave head of `wave/q7-propagation` |

**Scope.** The findings of ONE live pass of
`scripts/tasks/verify-citations.ts --live` over all 199 records of
`citation.csl.json`, run by the propagation wave that carries the
verification process from `08-sp-clock` to this repository. The report
itemises every row the pass made a FINDING (40 `MISMATCH`, 4
`NO-DOI-CANDIDATE`) with the register's own values quoted, so that the
stamped clauses of those rows read `discrepancy reported (CIT-002)`. No
record field was edited by this wave: the only change to
`citation.csl.json` is the embedded clause. The 91 `MATCH` rows carry
`fields match` and the 64 `NO-DOI-NEGATIVE` rows carry `no DOI record
(negative title search)`; neither is itemised here.

## Method

- Resolve: a `10.5281`/`10.48550` DOI at DataCite, every other `10.x` DOI
  at Crossref, a record with no DOI to the negative title search (both
  routes are the script's own; one request per 1.1 s, one retry, a 900 s
  runtime budget, every record answered — 0 blocked).
- Compare field by field: `title`, `author` family sequence, `issued`
  year, `container-title`, `volume`/`issue`/`page`, `type` through the
  closed Crossref→CSL map; case and punctuation are representation.
- The `donsetch search` second path over the no-DOI rows was NOT run by
  this wave (the tool is not available in this session); the two
  in-script routes are the ones quoted in the pass's own table, and the
  second path stays open as an open item, without affecting any clause.

## Counts

| Quantity | Value |
|---|---|
| records verified | 199 of 199 |
| records with a DOI | 131 — 91 `MATCH`, 40 `MISMATCH` |
| records without a DOI | 68 — 64 `NO-DOI-NEGATIVE`, 4 `NO-DOI-CANDIDATE` |
| `MISMATCH` (finding) | **40** |
| `NO-DOI-CANDIDATE` (finding) | **4** |
| `BLOCKED` / `UNRESOLVED` | 0 / 0 |
| records edited by this wave | 0 — report, never fix |

## The 44 findings, with the register's own values

| key | verdict | authority | finding |
|---|---|---|---|
| `baez2002` | MISMATCH | https://api.crossref.org/works/10.1090/S0273-0979-01-00934-X | container-title: record "Bulletin of the AMS" vs registry "Bulletin of the American Mathematical Society" (different venue) |
| `bfss1997` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevD.55.5112 | title: record "M theory as a matrix model: A conjecture" vs registry "<mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML" display="inline"> |
| `bao2019` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP11(2019)069 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `bender2021` | MISMATCH | https://api.crossref.org/works/10.1145/3442188.3445922 | container-title: record "Proceedings of FAccT '21" vs registry "Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency" (different venue) |
| `benioff1976` | MISMATCH | https://api.crossref.org/works/10.1063/1.522953 | title: record "Models of Zermelo Frankel set theory as carriers for the mathematics of physics. I and II" vs registry "Models of Zermelo Frankel set theory as carriers for the mathematics of physics. I" (one title contains the other (truncation or extension)); page: record "618-628 and 629-640" vs registry "618-628" |
| `bhaskar2008` | MISMATCH | https://api.crossref.org/works/10.4324/9780203090732 | issued: record "2008" vs registry "2013 (published-online/issued), 2014 (created)" (no registry year equals the record) |
| `borger2009` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.0906.3146 | title: record "Λ-rings and the field with one element" vs registry "Lambda-rings and the field with one element" (wording differs) |
| `bottmilnor1958` | MISMATCH | https://api.crossref.org/works/10.1090/S0002-9904-1958-10166-4 | container-title: record "Bull. AMS" vs registry "Bulletin of the American Mathematical Society" (different venue) |
| `boussosusskind2011` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevD.85.045007 | container-title: record "Phys. Rev. D" vs registry "Physical Review D" (different venue) |
| `colemanmandula1967` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRev.159.1251 | title: record "All possible symmetries of the S matrix" vs registry "All Possible Symmetries of the |
| `connesconsani2010` | MISMATCH | https://api.crossref.org/works/10.1112/S0010437X09004692 | title: record "Schemes over 𝔽₁ and zeta functions" vs registry "Schemes over 𝔽 |
| `cds1998` | MISMATCH | https://api.crossref.org/works/10.1088/1126-6708/1998/02/003 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `cotler2017` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP05(2017)118 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `cubitt2015` | MISMATCH | https://api.crossref.org/works/10.1038/nature16059 | author: record "cubitt; pérez garcía; wolf" vs registry "cubitt; perez garcia; wolf" (names differ) |
| `dardashti2019` | MISMATCH | https://api.crossref.org/works/10.1017/9781108671224 | title: record "Why Trust a Theory?" vs registry "Why Trust a Theory?: Epistemology of Fundamental Physics" (one title contains the other (truncation or extension)) |
| `declerck2025` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Wheeler%E2%80%93DeWitt%20wavefunctions%20for%205d%20BKL%20dynamics%2C%20automorphic%20L-functions%20and%20complex%20primon%20gases&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Wheeler%E2%80%93DeWitt%20wavefunctions%20for%205d%20BKL%20dynamics%2C%20automorphic%20L-functions%20and%20complex%20primon%20gases&page[size]=5 | candidate: Crossref 10.1007/jhep11(2025)160, DataCite 10.48550/arxiv.2507.08788 — report, never auto-add |
| `dirac1931` | MISMATCH | https://api.crossref.org/works/10.1098/rspa.1931.0130 | container-title: record "Proceedings of the Royal Society of London A" vs registry "Proceedings of the Royal Society of London. Series A, Containing Papers of a Mathematical and Physical Character" (different venue) |
| `elvang2026` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=String%20theory%20from%20maximal%20supersymmetry&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=String%20theory%20from%20maximal%20supersymmetry&page[size]=5 | candidate: Crossref 10.1007/jhep07(2026)105 — report, never auto-add |
| `frobenius1878` | MISMATCH | https://api.crossref.org/works/10.1515/crll.1878.84.1 | title: record "Über lineare Substitutionen und bilineare Formen" vs registry "Ueber lineare Substitutionen und bilineare Formen." (wording differs) |
| `fultonharris1991` | MISMATCH | https://api.crossref.org/works/10.1007/978-1-4612-0979-9 | issued: record "1991" vs registry "2004 (published-print/issued), 2011 (created)" (no registry year equals the record) |
| `gelfert2019` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-030-32722-4_1 | container-title: record "Model-Based Reasoning in Science and Technology" vs registry "Studies in Applied Philosophy, Epistemology and Rational Ethics" (different venue) |
| `godel1931` | MISMATCH | https://api.crossref.org/works/10.1007/bf01700692 | container-title: record "Monatsh. Math. Phys." vs registry "Monatshefte für Mathematik und Physik" (different venue) |
| `hacking1983` | MISMATCH | https://api.crossref.org/works/10.1017/cbo9780511814563 | title: record "Representing and Intervening" vs registry "Representing and Intervening: Introductory Topics in the Philosophy of Natural Science" (one title contains the other (truncation or extension)) |
| `hartnollyang2025` | MISMATCH | https://api.crossref.org/works/10.1007/jhep07(2025)281 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `heemskerk2009` | MISMATCH | https://api.crossref.org/works/10.1088/1126-6708/2009/10/079 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `heydeman2018` | MISMATCH | https://api.crossref.org/works/10.4310/atmp.2018.v22.n1.a4 | title: record "Tensor networks, p-adic fields, and algebraic curves: Arithmetic and the AdS₃/CFT₂ correspondence" vs registry "Tensor networks, $p$-adic fields, and algebraic curves: arithmetic and the $\mathrm{AdS}_3 / \mathrm{CFT}_2$ correspondence" (wording differs) |
| `huertaschreiber2018` | MISMATCH | https://api.crossref.org/works/10.1007/s11005-018-1110-z | container-title: record "Lett. Math. Phys." vs registry "Letters in Mathematical Physics" (different venue) |
| `huggettwuthrich` | MISMATCH | https://api.crossref.org/works/10.1093/oso/9780198758501.001.0001 | author: record "huggett; wüthrich" vs registry "wüthrich; huggett" (same names, different order) |
| `jaffequinn1993` | MISMATCH | https://api.crossref.org/works/10.1090/s0273-0979-1993-00413-0 | container-title: record "Bulletin of the AMS" vs registry "Bulletin of the American Mathematical Society" (different venue) |
| `julia1990` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-642-75405-0_3 | title: record "Statistical theory of numbers" vs registry "Conformal Field Theory on a Riemann Surface" (wording differs); author: record "julia" vs registry "ooguri" (names differ); container-title: record "Number Theory and Physics" vs registry "Springer Proceedings in Physics" (different venue); page: record "276-293" vs registry "33-43" |
| `ladyman1998` | MISMATCH | https://api.crossref.org/works/10.1016/s0039-3681(98)80129-5 | container-title: record "Stud. Hist. Phil. Sci." vs registry "Studies in History and Philosophy of Science Part A" (different venue) |
| `laporta1996` | MISMATCH | https://api.crossref.org/works/10.1016/0370-2693(96)00439-x | title: record "The analytical value of the electron (g−2) at order α³ in QED" vs registry "The analytical value of the electron (g − 2) at order α3 in QED" (wording differs); container-title: record "Phys. Lett. B" vs registry "Physics Letters B" (different venue) |
| `manin1989` | MISMATCH | https://api.crossref.org/works/10.1016/b978-0-12-218100-9.50017-0 | title: record "Reflections on arithmetical physics" vs registry "REFLECTIONS ON ARITHMETICAL PHYSICS**Dedicated to Alexander Grothendieck on his 60th birthday." (one title contains the other (truncation or extension)) |
| `manin2004` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-642-18908-1_23 | title: record "Real multiplication and noncommutative geometry" vs registry "Real Multiplication and Noncommutative Geometry (ein Alterstraum)" (one title contains the other (truncation or extension)) |
| `manin2008` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.0809.1564 | title: record "Cyclotomy and analytic geometry over 𝔽₁" vs registry "Cyclotomy and analytic geometry over F_1" (wording differs) |
| `marolfmaxfield2020` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP08(2020)044 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `sdual2015` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-319-16655-1_13 | container-title: record "Romanian Studies in Philosophy of Science" vs registry "Boston Studies in the Philosophy and History of Science" (different venue) |
| `pastawski2015` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP06(2015)149 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `rattazzi2008` | MISMATCH | https://api.crossref.org/works/10.1088/1126-6708/2008/12/031 | title: record "Bounding scalar operator dimensions in 4D CFT" vs registry "Bounding scalar operator dimensions in 4<i>D</i>CFT" (wording differs); container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `steiner1998` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=The%20Applicability%20of%20Mathematics%20as%20a%20Philosophical%20Problem&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=The%20Applicability%20of%20Mathematics%20as%20a%20Philosophical%20Problem&page[size]=5 | candidate: Crossref 10.4159/9780674043985 — report, never auto-add |
| `thooft1993` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.gr-qc/9310026 | author: record "t hooft" vs registry "hooft" (names differ) |
| `wallerstein1991` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Geopolitics%20and%20Geoculture%3A%20Essays%20on%20the%20Changing%20World-System&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Geopolitics%20and%20Geoculture%3A%20Essays%20on%20the%20Changing%20World-System&page[size]=5 | candidate: Crossref 10.2307/20045015 — report, never auto-add |
| `wigner1960` | MISMATCH | https://api.crossref.org/works/10.1002/cpa.3160130102 | title: record "The unreasonable effectiveness of mathematics in the natural sciences" vs registry "The unreasonable effectiveness of mathematics in the natural sciences. Richard courant lecture in mathematical sciences delivered at New York University, May 11, 1959" (one title contains the other (truncation or extension)) |
| `yanofsky2003` | MISMATCH | https://api.crossref.org/works/10.2178/bsl/1058448677 | container-title: record "Bull. Symbolic Logic" vs registry "Bulletin of Symbolic Logic" (different venue) |

The rows are classified as the pass classified them, and none of them is
repaired here: the record stays exactly as cited, and the fix — if the
author rules on one — is a separate, explicit act.

## Disposition

- The 44 findings are stamped `Registry check: <Authority>, 2026-12-20;
  discrepancy reported (CIT-002).`; the 91 matches carry `fields match`
  and the 64 negative rows `no DOI record (negative title search)`;
  `pnpm run csl:verify` re-checks every clause offline.
- Open: the `donsetch search` second path over the 68 no-DOI rows; the
  author's rulings on the 44 findings — a record whose title, author,
  year, venue or `type` the register disagrees with is never repaired by
  a wave, and neither is a DOI candidate that is added only by his call.

---

## Related documents

- `docs/citations.md` §4 step 1 — the process this pass executes, named
  family-wide.
- `08-sp-clock` `docs/reports/20261220_CIT-002_61_record_registry_verification.md`
  — the first application of the process.


---

## Addendum (2026-12-21) — MATERIAL fixes applied

Applied on branch `wave/cit-material` under the operator's ruling on the
triage `CIT_TRIAGE_20261221`: every MATERIAL row of that triage is applied,
the `type` rows included at the triage's medium confidence, one rejection
noted below. The rows of this report stay untouched as the snapshot of the
pass; this section records the settlement.

| key | field | before | after | authority |
|---|---|---|---|---|
| `julia1990` | DOI | `10.1007/978-3-642-75405-0_3` | `10.1007/978-3-642-75405-0_30` | Crossref, 2026-12-21 (`_3` is Ooguri's chapter, pp 33-43; `_30` is Julia, *Statistical Theory of Numbers*, pp 276-293 — the record's own title, author and pages) |

The clause stays `Registry check: Crossref, …; discrepancy reported (CIT-002).`

Derived artifacts were regenerated with `pnpm run metadata`
(`src/bibliography.bib` and `CITATION.cff` follow the records; `.zenodo.json`
moves only in the reference and related-identifier lines these records drive
and is byte-identical across regeneration runs). Gates after the edit:
`csl:check`, `csl:verify`, `selfcitations:check`, `preprint-notes:check`
(where the repository carries it), `type-check`, `test:build` and the full
`validate`. Nothing was pushed; the work is a local `--no-ff` merge of
`wave/cit-material`.

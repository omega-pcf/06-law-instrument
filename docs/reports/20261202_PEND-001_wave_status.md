# PEND-001 — wave status of this repository

| Field | Value |
|---|---|
| **id** | `PEND-001` |
| **title** | Wave status: what is closed, what is open, what waits on an order |
| **status** | live list |
| **date** | 2026-12-02 |
| **version** | 1.0 |

Scope: the waves that carry this repository from the scaffold to a
releasable state. Rows are updated in place when a wave closes, and the
dated report of that wave records how it closed. A count is never a
decision: every open row names the gate that closes it or the person whose
word does.

| wave | subject | state | evidence |
|---|---|---|---|
| `SCF-001` | scaffold, identity, gates | **closed** | [20261202_SCF-001_scaffold_and_gate_status.md](20261202_SCF-001_scaffold_and_gate_status.md) |
| `CIT-001` | the 199 reference records | **closed** | [20261202_CIT-001_199_record_verification.md](20261202_CIT-001_199_record_verification.md); `pnpm run csl:check` → 199 items, 0 errors, 0 warnings |
| `BLD-001` | the v0.1.0 artifacts | **closed** | `chore(build): generate the v0.1.0 artifacts`; 59 pages, 0 `!`, 0 undefined citations or references in `build/main.log` |
| `MNT-001` | skill split and family documentation | **closed** | the family skill went 99,972 → 83,819 characters with three sections moved to its `references/`; `posted-content` corrected there and in the five siblings; the five-repository cardinal dropped from `docs/usage.md`, `docs/architecture.md`, `docs/citations.md` and `scripts/shared-files.json` of each sibling (commits `37cbf42`, `fc1120a`, `04ada1e`, `793f9e1`, `53be08d`) |
| `MRG-001` | class conversion | **open** | `article` → `amsart` with a biblatex bibliography, the `\datename` label, the address and e-mail blocks, `\subjclass` and `\keywords`; by procedure it starts as a plan in `docs/reports/`, and only then edits `main.tex` |
| `TST-001` | verification suite | **open** | the round's scripts under `rounds/v1/datos/` are ported individually into `tests/`, each claim of the manuscript backed by a test; blocked by `MRG-001`, whose apparatus the counts and selfcite markers belong to |
| `FIG-001` | figures | **open — the author's decision** | the manuscript carries no external figure (`\includegraphics` = 0, one TikZ diagram) and the registry in `scripts/figures/` is empty; the four analysis figures of the round stay under `rounds/v1/datos/figuras/` unless the author wants them in the document |
| `LEAN-001` | Lean project | **not applicable today** | the manuscript cites no Lean declaration, so there is no `lean/` directory and no `verify:lean`; the wave exists only if that changes |
| `REL-001` | publication | **open — an order is required** | no remote, no tag, no release, no Zenodo record (the `badge` region of the README is empty by design), no website entry |

## Carried pendings (measured, not decided)

- **Nine entries are never cited.** `archer1998`, `benton1998`,
  `boethius1867`, `collier1998`, `descartes1637d`, `harremadden1975`,
  `kaplan1964`, `maslow1966`, `tamayo2009` keep their records because the
  bibliography prints them; whether the manuscript should cite them is the
  author's.
- **Five records no authority confirms** (`programa`, `hermite1858`,
  `hurwitz1898`, `sierra2009`, `tamayo2009`) keep their shipped metadata
  and are listed in `CIT-001`; two of them (`programa`, `hessen351`) carry
  no `issued` date, since none exists.
- **Family wording still says five repositories** in files the manifest
  pins — `scripts/tasks/manifest.ts`, `docs/witness-contract.md`,
  `docs/witness-decisions.md` — and in the dated `docs/specs/` and
  `docs/reports/` of the siblings. A pinned file can only change with the
  port procedure (all repositories at once, then `pnpm run manifest` in
  each), so it is reported and not edited here.
- **`docs/figures.md` joins the tree with the first figure**, and
  `docs/counts.md` grows its counters with `TST-001`; both are named in
  `docs/README.md` as documents that arrive with the work that produces
  them.

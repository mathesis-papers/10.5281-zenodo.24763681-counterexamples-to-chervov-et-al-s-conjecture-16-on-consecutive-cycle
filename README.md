# Counterexamples to Chervov et al.'s Conjecture 16 on consecutive-cycle Schreier graphs

**Authors:** Haobo Ma, Wenlin Zhang

We refute the four- and five-cycle clauses of Chervov et al.'s Conjecture 16 (arXiv:2603.22195v1, Section 8.8, pp. 74–75; five-cycle formula on p. 75). At length five, the four-cycle formula conflicts with the source's own Table 2. More generally, for two zeros and N >= 5 with N congruent to 2 modulo 3, the diameter and eccentricity of the sorted word are both (2N-1)/3, one more than predicted. For five-cycles, both statistics are invariant under exchanging the numbers of zeros and ones, but the proposed formula assigns different values to exactly floor((N+1)/4) complementary weight pairs at odd length and to none at even length.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24763682](https://doi.org/10.5281/zenodo.24763682)
- Concept DOI: [https://doi.org/10.5281/zenodo.24763681](https://doi.org/10.5281/zenodo.24763681)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [chervov-2026-cayleypy4-conjecture-sixteen-refutation](https://mathesis-omega-research.apps.chrono-ai.fun/papers/chervov-2026-cayleypy4-conjecture-sixteen-refutation?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counterexamples to Chervov et al.'s Conjecture 16 on consecutive-cycle Schreier graphs. Mathesis, version 3. https://doi.org/10.5281/zenodo.24763682

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a08fce83f05750b5ec9a34606cfe3fc31e6fafbf/D5/S3/Combinatorics/ShrunkenGrassmannianConjectureSixteenRefutation.lean#L62) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a08fce83f05750b5ec9a34606cfe3fc31e6fafbf/D5/S3/Combinatorics/ShrunkenGrassmannianConjectureSixteenRefutation.lean#L62) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a08fce83f05750b5ec9a34606cfe3fc31e6fafbf/D5/S3/Combinatorics/ShrunkenGrassmannianConjectureSixteenRefutation.lean#L62) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.

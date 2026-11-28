> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

## Exact-Final-Source Delta Re-Review: `fixed-triple-reduction`

**Verdict: `GO-WITH-NOTES`**

All 12 files in [release-candidate/fixed-triple-reduction]([local source reference]) match the claimed final SHA-256 manifest, the delta from the prior frozen `final` candidate is strictly confined to wrapper metadata ([CITATION.cff]([local source reference])) and UTF-8 glyph repairs ([README.md]([local source reference]) and companion [parity-history-sampling/README.md]([local source reference])), and the fresh assertion-enabled rerun of [verify.py]([local source reference]) passed with exit `0`. Non-blocking notes remain regarding disclosed finite-checker scope, pre-release identifiers, and sandbox tool absences (`git` CLI and `PyYAML`).

> **Scope & Independence:** Read-only delta verification from a Resources and Reproducibility lens (`no edits`, `no installations`, `no subagents`, `no Git writes/Lean/Lake/SSH`). Ordinary `BPP` versus `BQP` remains open. In the companion work, the sampling raw certificate and estimator bound stand independently, while its arbitrary-decision application imports the `fixed-triple-reduction` compiler. This report is not human peer review, Lean certification, or novelty attestation.

---

### 1. Fresh Execution & Verification Log

| Check | Command / Source | Observed Outcome |
| :--- | :--- | :--- |
| **Standalone checker (required)** | `cd [private review workspace]\release-candidate\fixed-triple-reduction; python -B verify.py` | **Exit `0`** (`Python 3.14.10`, `__debug__ == True`; lines 173–174 enforce no `-O`):<br>• `192 exact six-wire operator columns agree, including global signs`<br>• `7 explicit cubic path sums agree with independent Walsh evolution`<br>• `8 integer return-time bounds agree with direct 8 by 8 matrix powers`<br>• `5 signed source fixtures and one fully expanded inverse-replacement word agree` |
| **Manifest & delta hash check** | Python `hashlib.sha256` comparison of `final/fixed-triple-reduction` vs `release-candidate/fixed-triple-reduction` | **Exit `0`**: All 12 files present; exact match to all 12 `old_sha` and `final_sha` values in the request. Only `CITATION.cff` and `README.md` changed. |
| **UTF-8 & glyph verification** | Python `read_bytes().decode('utf-8')` + `difflib.unified_diff` | **Exit `0`**: Both `README.md` files are valid UTF-8 with only the expected glyph repairs (`·` `U+00B7`, `−` `U+2212`). |
| **Git commit binding** | `git rev-parse HEAD` | **Failed (`CommandNotFoundException`)**: `git` is not in sandbox PATH; commit `a5ffb09c3908ba326f7af93f7dc22a36d98bd586` was not verified via Git CLI (recorded in [release-candidate-git-binding.json]([local source reference])). |
| **Local YAML/CFF parse** | `python -B -c "import yaml ..."` | **Skipped (`PyYAML not installed`)**: [CITATION.cff]([local source reference]) inspected directly; CFF 1.2 schema validation was not locally re-executed. |

---

### 2. Delta & Hash-Coverage Verification

#### A. Claimed Hash Coverage (12 / 12 Files Verified)
Computed directly from [release-candidate/fixed-triple-reduction]([local source reference]) against [final/fixed-triple-reduction]([local source reference]):

| File | Verified `final_sha` (SHA-256) | Matches `old_sha`? |
| :--- | :--- | :--- |
| [.gitattributes]([local source reference]) | `3131783d82f971e1a661deab7c0888410a6cdf225968b5a0989816e70a1878c6` | `True` |
| [.gitignore]([local source reference]) | `b2c0e0e54979e75cc2929ab14d3cd72c06cdd84c0f781455889a54f0fa8ac9c6` | `True` |
| [.zenodo.json]([local source reference]) | `96f5bbcda68e09999ba96cf933cc625e1104e1526e826f1e97757a5cf8c09835` | `True` |
| [CITATION.cff]([local source reference]) | `6686bf920daae74d23e0c979ab50cb77b296f49cd9dcad738d6a103f2f4babc4` | `False` |
| [LICENSE]([local source reference]) | `02ebe535bd31a7e7010e24893e0de8e962a0949e190f8e2c16706116288629cc` | `True` |
| [README.md]([local source reference]) | `98d275af8dcdd6ab63192637ad71db9e05165206e8b695135254df6a15de8a3e` | `False` |
| [compiler.py]([local source reference]) | `b880224c89581ec4c529e52ab3a05a920ce4de2d8ddaa2583d2e499d57415bd0` | `True` |
| [lean-certification-plan.md]([local source reference]) | `976963272e4e1aa430dc88ac7767f40f2702d9b88a955fa22cea9a03bbb76df1` | `True` |
| [manuscript.pdf]([local source reference]) | `11d8f626f86eac83878373f514bb38ed39d05d1cd2c4f3cb89d54267516b39d2` | `True` |
| [manuscript.tex]([local source reference]) | `fcf7970bbb0d0aef6212893f9756a6d7d740049e862f0c8d22305799f0bfc2fa` | `True` |
| [review.md]([local source reference]) | `05b63ee46ec6dadcff6b4aa797b441d8f3b28ac2fe16a96523a757e6e1027668` | `True` |
| [verify.py]([local source reference]) | `95de3c00ba8fef4c4b08f1b0c1bd128dabfcbb06566da40a0bf3c7cc17d45f3a` | `True` |

#### B. Verified Wrapper Corrections
1. **[CITATION.cff]([local source reference]) (Resolved):** Unified diff confirms the sole change is removing the trailing line `type: article`. All remaining fields (`cff-version: "1.2.0"`, title, author/ORCID, `version: "1.0.0"`, `license: CC-BY-4.0`, `doi: "10.5281/zenodo.24623150"`, `url`, `repository-code`, `date-released: "2026-11-27"`) are untouched.
2. **[README.md]([local source reference]) (Resolved):** Unified diff confirms only lines 3 and 35 changed, replacing `Ã‚Â·` with UTF-8 `·` (`0xb7`, 3,577 bytes total, valid UTF-8).
3. **Companion [parity-history-sampling/README.md]([local source reference]) (Resolved):** Unified diff confirms only lines 3 and 5 changed, replacing `Ã‚Â·` with `·` (`0xb7`) and `Ã¢Ë†â€™` with `−` (`0x2212`, 3,444 bytes total, valid UTF-8). Companion `CITATION.cff` had no diff.

---

### 3. Residual Findings & Notes

The prior Low cosmetic finding (README mojibake) is **cleared**. The following informational residual notes remain:

1. **Finite-check scope (disclosed in [README.md]([local source reference]) and [verify.py]([local source reference])):**
   - `apply_word` and `literal_path_sum` share the `phase_bit` helper.
   - `check_gate_columns` tests one representative wire tuple per gate on $N=6$ (`cnot(6, 4, 1)`, `paired_h(6, 1, 4)`, `single_ccz(6, (5, 0, 3))`), not arbitrary $N=6k$ or wire permutations.
   - `check_echo` tests five ideal signed source fixtures plus one precision-2 toy inverse replacement (`[INVERSE, 6, INVERSE]`); precision-16 forward words (e.g., 7,152,220 layers for a single Toffoli) are not propagated end-to-end.
   - Uniform polynomial output bounds ($O(N^3(s+1)^2)$), conservative integer search bit cost ($O(K^3)$), arbitrary-width gate identities, and the global $1/16$ telescoping error rest on the written informal proofs in [manuscript.tex]([local source reference]).
2. **Input model & external theorem imports:** Theorem 1 in [manuscript.tex]([local source reference]) uses explicit (e.g., unary) width and imports real-gate universality (`\cite{aharonov}`), amplification, and Solovay–Kitaev constant-arity controlled-gate synthesis (`\cite{sk}`). [lean-certification-plan.md]([local source reference]) remains C1 intake only, with no formal Lean/mathlib proofs claimed.
3. **Pre-release metadata & local tooling limits:** Reserved DOIs (`10.5281/zenodo.24623150`, `10.5281/zenodo.24623152`) and GitHub URLs in [CITATION.cff]([local source reference]) and [.zenodo.json]([local source reference]) are pre-release identifiers; `git` CLI was unavailable to verify commit `a5ffb09c3908ba326f7af93f7dc22a36d98bd586` directly; and CFF 1.2 schema validation was not locally re-run (`PyYAML` absent).

> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

# Prepublication Review: `fixed-triple-reduction` (Resources & Reproducibility)

- **Verdict:** `GO-WITH-NOTES`
- **Target:** `fixed-triple-reduction` (reported frozen candidate `6005078dcaceb51fb0da21d6f8eecb568642d712`)
- **Reviewed Copy:** `[private review workspace]/frozen/fixed-triple-reduction` (read-only; no files modified)
- **Reviewer Role / Lens:** `agy` — Resources and Reproducibility (Gemini 4 Hydrogen High)

---

## 1. Execution & Reproducibility Verification

### Exact Standalone Checker Run
- **Command:**
  `Set-Location '[private review workspace]\frozen\fixed-triple-reduction'; python -B verify.py`
- **Assertions (`__debug__`):** Enabled (no `-O`; [verify.py]([local source reference]) explicitly aborts if `not __debug__`).
- **Exit Code:** `0`
- **Complete Checker Output:**
  ```text
  192 exact six-wire operator columns agree, including global signs
  7 explicit cubic path sums agree with independent Walsh evolution
  8 integer return-time bounds agree with direct 8 by 8 matrix powers
  5 signed source fixtures and one fully expanded inverse-replacement word agree
  ```
- **Observed Read-Only Diagnostic (Single-Toffoli Fixture):**
  Running `compile_circuit(3, [("TOFFOLI", (0, 1, 2))], 2, input_bits=3)` directly via `python -B -c ...` yielded:
  `w=6, ideal_len=712, M=354, K=11328, period=20204, L=7152220, runs_len=712, t=0.04s` (where `t` is `recurrence_period(11328)` wall time).

### Author-Side Verification vs. Independent Mathematical & Static Review
- **Author-supplied checker ([verify.py]([local source reference])):** Empirically checks exact integer/rational arithmetic only on small fixed instances: $N=6$ gate columns for `cnot(6,4,1)`, `paired_h(6,1,4)`, `single_ccz(6,(5,0,3))` ([L55-L75]([local source reference])); 7 short 6-wire path sums of length $\le 3$ ([L78-L97]([local source reference])); 8 return-time bounds $K \in \{1,2,3,7,16,31,64,127\}$ against exact $8\times 8$ integer powers of $\sqrt{8}J$ via the rank-2 Gram identity $2G^2 = \operatorname{tr}(G)G$ ([L116-L140]([local source reference])); and 5 ideal 3-wire echo fixtures plus 1 expanded toy replacement `[INVERSE, 6, INVERSE]` at `error_denominator=2` ([L143-L169]([local source reference])).
- **Independent static & mathematical verification (this review):** Audited every line of [compiler.py]([local source reference]), [manuscript.tex]([local source reference]), companion [parity-history-sampling/manuscript.tex]([local source reference]), and all repository metadata files, plus primary literature cross-checks via web search.

---

## 2. Detailed Resource, Mathematical & Reproducibility Findings

### Finding 1 — [INFO] Integer Bit Complexity, Search Cost, and Explicit-vs-Run-Length Output
- **Sources:** [manuscript.tex]([local source reference]), [L63-L75]([local source reference]); [compiler.py]([local source reference]); [README.md]([local source reference]).
- **Assessment (Sound):**
  - On $\operatorname{span}(u,v)$ ($u=\ket{111}$, $v=H^{\otimes 3}u$, $\langle u,v\rangle=-1/\sqrt{8}$), $J = H^{\otimes 3}\ccz$ has determinant $1$ and trace $1/\sqrt{2}$, giving eigenvalues $e^{\pm i\theta}$ with $\cos(2\theta) = -3/4$, and $J^2 = I$ on $\operatorname{span}(u,v)^\perp$.
  - The integer recurrence $a_0=2$, $a_1=-3$, $a_{j+1}=-3a_j-4a_{j-1}$ satisfies $a_j = 2^{j+1}\cos(2j\theta)$, so $|a_j| \le 2^{j+1}$ ($O(j)$ bits). Testing $(2\cdot 2^j - a_j)K^2 \le 2^j$ avoids floating-point/trigonometric precision issues and compares $\|J^{2j}-I\|^2 \le 1/K^2$ using $O(j + \log(K+1))$ bits per step. Pigeonhole over $\lceil 2\pi K\rceil \le 7K$ intervals guarantees termination at $1 \le j \le 7K$, so `recurrence_period(K)` runs in $O(K^2\log K)$ bit operations (polynomial in $K$).
  - For $n$ source wires and $s$ source + input-prep gates, `width` $N = 6\lceil(n+1)/6\rceil = O(n)$, $b = N/3 = O(n)$, formal word length $S_0 = O(n(s+1))$, and inverse count $M \le S_0$. Hence $K = 16bM = O(n^2(s+1))$ and explicit output length $L \le S_0 + 2jM = O(n^3(s+1)^2)$ are polynomial in $(n,s)$.
  - **Explicit vs. run-length:** [manuscript.tex]([local source reference]) specifies explicit width (e.g., unary) and explicit layer lists so the reverse `PromiseBQP` Hadamard-test reduction has polynomial input size. [compiler.py]([local source reference]) returns run-length tuples via `compile_circuit` and streams explicit layers via `expand_runs`, which is clearly documented in [README.md]([local source reference]) and [manuscript.tex]([local source reference]).

### Finding 2 — [NOTE] Large Constant-Factor Overhead & Unexpanded `error_denominator=16` Fixtures in `verify.py`
- **Sources:** [verify.py]([local source reference]); [compiler.py]([local source reference]).
- **Observation:** Although $L = O(n^3(s+1)^2)$ is asymptotically polynomial, the constant factors are large: our read-only inspection of `compile_circuit(3, [("TOFFOLI", (0, 1, 2))], 2, input_bits=3)` produced $L = 7{,}152{,}220$ explicit layers (`M=354`, `K=11328`, `period=20204`) for a single 3-wire Toffoli. Consequently, `verify.py`'s `check_echo()` does *not* simulate the expanded forward layers of any of the 5 `error_denominator=16` source fixtures; it validates their ideal words (`apply_word(ideal, ...)`) and `positive_runs` structural invariants, and only expands/propagates a synthetic 3-token word `[INVERSE, 6, INVERSE]` at `error_denominator=2`. Similarly, `check_gate_columns()` and `check_paths()` only exercise $N=6$ and a single target permutation `(5,0,3)` in `single_ccz`. General $N \ge 12$, arbitrary wire permutations, and the $1/16$ error bound on full circuits rest on the analytic proofs in [manuscript.tex]([local source reference]).
- **Static check of `single_ccz` and `echo_word` for arbitrary $N \ge 6$:** Static inspection confirms `labels` permutation tracking in [compiler.py]([local source reference]) is sound for any 3 distinct wires (each placed `destination` in `(3,1,2)` holds a distinct target wire that is never revisited by later `sites` lookups), and every compiled logical gate (`H`, `X`, `Z`, `CZ`, `CCZ`, `TOFFOLI` decomposition) is an involution, matching `echo = schedule + [diagonal(1<<output)] + list(reversed(schedule))` ([L105-L106]([local source reference])).

### Finding 3 — [INFO] Precision, Amplification, Width, and Final Wrapper Claims
- **Sources:** [manuscript.tex]([local source reference]), [L75-L88]([local source reference]); [README.md]([local source reference]).
- **Assessment (Sound, with minor phrasing note):**
  - **Width:** `width = 6 * ((data_wires + 6) // 6)` gives the smallest multiple of $6$ at least $n+1$, reserving wire $n$ (`data_wires`) to pair unmatched single-qubit Hadamards (`paired_h(width, sites[0], data_wires)`), ensuring $2 \mid N$ (`full_h`), $3 \mid N$ (disjoint triples), and $N \ge 6 \ge 4$ (`single_ccz` on `(3,1,2)`).
  - **Precision & Amplification:** Tensor telescoping gives $\|B^{2j}-I\| \le b/K$ and $\|B^{2j-1}-B^{-1}\| \le b/K$; unitary product telescoping gives $\|V - V_{\text{ideal}}\| \le Mb/K = 1/16$, so $|A(V)-(1-2p)| \le 1/16$. Source amplification to $p \le 1/6$ or $p \ge 5/6$ yields $|A(V)| \ge 2/3 - 1/16 = 29/48 > 1/2$.
  - **Wrapper claims & `BQP` vs `PromiseBQP`:** Theorem 1 proves completeness for `PromiseBQP` under deterministic polynomial-time many-one reductions. The sentence at [manuscript.tex]([local source reference]) ("Restriction to sources deciding total languages gives the same implication for ordinary BQP languages") is slightly compressed—any total `BQP` language reduces to the promise problem (making the promise problem `BQP`-hard), without claiming the promise problem itself is a total language. [README.md]([local source reference]) and [manuscript.tex]([local source reference]) explicitly state that ordinary `BPP` vs `BQP` remains open.

### Finding 4 — [NOTE] Companion Dependency (`parity-history-sampling`) & Unchecked Certificate Modules
- **Sources:** [parity-history-sampling/manuscript.tex]([local source reference]), [L76-L96]([local source reference]), [L112-L113]([local source reference]); [compiler.py]([local source reference]), [L125-L137]([local source reference]).
- **Explicit Separation & Import Boundary:**
  - `parity-history-sampling`'s raw second-moment lower bound ($\mathbb{E}_q[|c_h/q(h)|^2] \ge 2^{b(L-10)}$) is mathematically independent of `fixed-triple-reduction`.
  - However, `parity-history-sampling` Theorem 1's *arbitrary amplified quantum-decision padding* explicitly imports `fixed-triple-reduction`: it takes the ideal formal word $V$ from `echo_word` (`width` divisible by 6), prepends the 8-layer parallel-edit prefix $P$ and its formal inverse $P^{-1}$ (`[INVERSE, E_t, INVERSE]` for the 7 nonzero layers and `[INVERSE]` for layer 3, adding 15 `INVERSE` tokens), and calls `positive_runs` / `recurrence_period` on the *combined* inverse count $M_{\text{total}} = M_{\text{ideal}} + 15$ so the total error stays $\le 1/16$.
  - Static inspection of `edit_masks(width, edit)` ([compiler.py]([local source reference])) confirms it correctly validates disjoint intra-triple tuples (`first == last` and `first not in occupied`) used by `P` and `P^{-1}`, while `compile_circuit` itself never emits multi-edit tuples.
- **Scope Note on Bareiss / Pruning / Permutation Checks:** Exact Bareiss leading-minor elimination (including pivots), matrix denominator/scaling $d$, exhaustive pruning over $114{,}688$ schedules, and permutation tests belong to `parity-history-sampling`'s finite certificate ([parity-history-sampling/manuscript.tex]([local source reference])) and its separate `verify.py`, which were **not** part of the read/execution scope of this `fixed-triple-reduction` review and were **not** checked here.

### Finding 5 — [INFO] Metadata & Primary Literature Consistency
- **Metadata:** [CITATION.cff]([local source reference]), [.zenodo.json]([local source reference]), [LICENSE]([local source reference]), [.gitignore]([local source reference]), [.gitattributes]([local source reference]), and [README.md]([local source reference]) are consistent on title, author, ORCID (`0009-0002-9123-7435`), license (`CC-BY-4.0`), and arXiv identifiers.
- **Primary Literature Cross-Check (via web search):**
  - Aharonov (`arXiv:quant-ph/0301040`): `{H, Toffoli}` real universality with polynomial overhead matches [manuscript.tex]([local source reference]).
  - Montanaro (`arXiv:1607.08473`, Propositions 1, 7, 8): circuit-cubic correspondence, `#P`-hardness at $\le 3$ variable occurrences, and BQP-hardness of additive gap approximation at circuit normalization match [manuscript.tex]([local source reference]).
  - Aaronson & Ambainis (`arXiv:1411.5729`, Theorem 25): explicit $k$-fold Forrelation `PromiseBQP`-completeness via paired-Hadamard + dummy-qubit gadget and degree-$\le 3$ layer functions matches [manuscript.tex]([local source reference]), [L88]([local source reference]).
  - Pashayan, Wallman & Bartlett (`arXiv:1503.07525` / `DOI:10.1103/PhysRevLett.115.070501`): quasiprobability 1-norm negativity scaling matches [parity-history-sampling/manuscript.tex]([local source reference]).

---

## 3. Actual Scope, Operations Used, and Failures
- **Files Read:** All 9 tracked text files in `frozen/fixed-triple-reduction` ([.gitattributes]([local source reference]), [.gitignore]([local source reference]), [.zenodo.json]([local source reference]), [CITATION.cff]([local source reference]), [LICENSE]([local source reference]), [README.md]([local source reference]), [compiler.py]([local source reference]), [manuscript.tex]([local source reference]), [verify.py]([local source reference])) and companion [parity-history-sampling/manuscript.tex]([local source reference]).
- **Files Not Read / Not Rebuilt:** `manuscript.pdf` (`66,196` bytes, binary PDF not rebuilt via `tectonic`) and `parity-history-sampling/verify.py` (out of scope for this target).
- **Commands Run:**
  - `python -B verify.py` in `frozen/fixed-triple-reduction` — **succeeded** (exit code `0`).
  - `Get-ChildItem -Force` on `frozen/fixed-triple-reduction` — **succeeded** (exit code `0`, confirmed 10 files).
  - Read-only `python -B -c ...` diagnostic on `compile_circuit(3, [("TOFFOLI", (0, 1, 2))], 2, input_bits=3)` — **succeeded** (exit code `0`).
  - `git -C ... rev-parse HEAD; git -C ... ls-files` — **failed** (exit code `1`: `git` not recognized in sandbox PATH; exact commit hash `6005078dcaceb51fb0da21d6f8eecb568642d712` is therefore as stated in the review prompt rather than independently re-queried via `git`).
- **Web Searches (`search_web`):** 2 initial parallel queries returned transient HTTP 503 (`gemini-3.5-flash-lite` unavailable); all 4 primary-literature topics succeeded on retry.
- **No Mutations / No Delegation:** No files were edited, no packages installed, no subagents or swarms invoked, and no Git/publication/Lean/SSH operations executed. No human peer review or formal certification is claimed; ordinary `BPP` vs `BQP` remains open.

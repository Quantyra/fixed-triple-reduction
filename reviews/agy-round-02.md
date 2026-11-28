> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

## Final Prepublication Re-Review Report: `fixed-triple-reduction`

**Verdict: `GO-WITH-NOTES`**

No publication-blocking mathematical, resource-complexity, or reproducibility defect remains in the frozen `fixed-triple-reduction` candidate (`[private review workspace]\final\fixed-triple-reduction`). The fixed-triple compiler reduction stands on its own written proofs, exact integer recurrence, and executable finite checks, and its interface with the companion `parity-history-sampling` manuscript is now explicitly specified and sound. Minor non-blocking notes remain (UTF-8 mojibake in `README.md` wrappers, disclosed finite scope of the verification script, pre-release DOI/URL metadata, and unverified external lookup for one 2026 citation due to transient search service unavailability).

> **Scope & Independence:** This review reflects an automated exact-source inspection and Python execution from a Resources and Reproducibility lens. It is not human peer review, formal Lean/kernel certification, or novelty certification. Ordinary `BPP` versus `BQP` remains open.

---

### 1. Actual Scope, Tools Executed, and Verification Log

All tracked files in the frozen target directory were read directly, along with the companion `manuscript.tex`, `README.md`, and `verify.py` in `parity-history-sampling`. No files were modified, no packages were installed, and no Git writes or Lean/Lake/SSH operations were performed.

| Operation | Target / Command | Outcome / Exact Output |
| :--- | :--- | :--- |
| **Standalone checker (required)** | `cd [private review workspace]\final\fixed-triple-reduction; python -B verify.py` | **Exit `0`** (`Python 3.14.10`, assertions enabled):<br>`192 exact six-wire operator columns agree, including global signs`<br>`7 explicit cubic path sums agree with independent Walsh evolution`<br>`8 integer return-time bounds agree with direct 8 by 8 matrix powers`<br>`5 signed source fixtures and one fully expanded inverse-replacement word agree` |
| **Static/API probe (read-only)** | `python -B -c "..."` in frozen `fixed-triple-reduction` | **Exit `0`**: Verified `compile_circuit(3, [('TOFFOLI', (0, 1, 2))], output=2, input_bits=3)` yields `width=6`, `712` runs, `7,152,220` explicit layers (`M=354`, `b=2`, `K=11328`, `j=10102 <= 7*K=79296`); confirmed `README.md` line 3 contains UTF-8 mojibake bytes `\xc3\x83\xe2\x80\x9a\xc3\x82\xc2\xb7`. |
| **Git hash check** | `git rev-parse HEAD; git ls-files` | **Failed (`CommandNotFoundException`)**: `git` is not installed in the sandbox PATH; directory contents were enumerated via `Get-ChildItem -Force` instead, so commit `4f60daa8e8f2ee7350926966b9b2ad8aaeec7a1e` was not re-verified via Git CLI. |
| **Primary literature search** | `search_web` | **Succeeded** for Montanaro (`1607.08473` Props 1, 7, 8), Aaronson–Ambainis (`1411.5729` Theorems 25, 26), and Aharonov (`quant-ph/0301040`).<br>**Failed (`HTTP 503`)** for Pashayan–Wallman–Bartlett (`1503.07525`) and Vasconcelos (`2609.34659`). |
| **Companion checker** | `parity-history-sampling/verify.py` | Inspected statically only (not executed, per single-target execution scope). |

---

### 2. Disposition of Round-One Revisions

1. **Explicit output length and membership synthesis** ([manuscript.tex]([local source reference]), [manuscript.tex]([local source reference]), [README.md]([local source reference])) — **DISPOSED (Sound).**
   - Width $N$ is specified explicitly (e.g., unary) and every layer is listed explicitly. Explicit forward length $L \le S_0 + 224bM^2 = O(N^3(s+1)^2)$ and explicit polynomial-in-value dependence on any optional `error_denominator` (rather than logarithmic in its binary length) are clearly stated.
   - Reverse direction (`PromiseBQP` membership) uses a Hadamard test on controlled-$(VH_N)$ acting on $\ket{0^N}$: for $A(V)\le -1/2$ vs $\ge 1/2$, ideal ancilla-$1$ probability $(1-A(V))/2$ is $\ge 3/4$ vs $\le 1/4$. Synthesizing the $O(NL)$ controlled constant-arity gates ($\le 4$ qubits) over a standard finite universal gate basis to total operator-norm error $\le 1/32$ via Solovay–Kitaev (`\cite{sk}`) shifts outcome probabilities by at most $1/32$ (via trace distance $\le \|\psi - \tilde{\psi}\| \le 1/32$), preserving a constant gap ($23/32$ vs $9/32$).
2. **Computational CNOT phase** ([manuscript.tex]([local source reference]), [compiler.py]([local source reference])) — **DISPOSED (Exact).**
   - On computational bit $u$ (wire $i$) and $X$-basis bit $v$ (wire $k$), $C = \mathrm{CZ}_{ij}$ and $T = H_N \mathrm{CZ}_{jk} H_N$ act on auxiliary wire $j$ as $Z_j^u$ and $X_j^v$. Both $CTCT$ and chronological $TCTC$ evaluate to $(X_j^v Z_j^u)^2 = (-1)^{uv} I_j$, implementing $\mathrm{CNOT}_{i \to k}$ with wire $j$ restored and global phase $+1$. Verified across all 64 basis columns in `verify.py`.
3. **Theorem 26 and recent neighboring normal forms** ([manuscript.tex]([local source reference])) — **DISPOSED (Accurate with unverified 2026 citation note).**
   - Aaronson–Ambainis Theorem 26 (whole programmable degree-3 phase polynomials in depth-organized layers) and Vasconcelos (`arXiv:2609.34659`, circuit-dependent disjoint nonlinear blocks) are accurately distinguished from the fixed, universally occupied triple cover across every row including boundaries, with an explicit non-priority disclaimer. (`arXiv:2609.34659` could not be checked online due to `search_web` HTTP 503.)
4. **Clearer ideal-padding timing** ([parity-history-sampling/manuscript.tex]([local source reference]), [parity-history-sampling/manuscript.tex]([local source reference]), [parity-history-sampling/README.md]([local source reference])) — **DISPOSED (Sound).**
   - The sampling manuscript explicitly distinguishes its standalone raw estimator/certificate theorem from its decision corollary, which imports `fixed-triple-reduction`'s ideal formal-inverse word $V$, prepends $P, P^{-1}$ in execution order (using $(BE)^{-1} = E B^{-1} = B^{-1}(BE)B^{-1}$ for parallel internal edits $E$), counts all formal inverses $M$ across the entire padded word *before* setting $K = 16bM$, and compiles forward layers once so total error stays $\le 1/16$ while leaving the 8 forward layers $P$ intact.
5. **Zero-edit diagnostic fix and broader phase/history regression checks** ([parity-history-sampling/verify.py]([local source reference]), [fixed-triple-reduction/verify.py]([local source reference])) — **DISPOSED (Verified statically; scope disclosed).**
   - Companion `parity-history-sampling/verify.py` adds an independent Boolean-monomial evaluator `literal_phase`, tests all 448 single-triple kernel entries across `edit in range(7)` (including `edit = 0`), and checks 256 projected histories across identity and cross-triple edits. In `fixed-triple-reduction/verify.py`, `check_paths` includes zero-edit cases `(0,)` and `(0, 0)`, though `apply_word` and `literal_path_sum` still share `phase_bit` (explicitly disclosed in `README.md`).
6. **Wrapper files and prospective Lean plan** — **DISPOSED (Consistent, with minor cosmetic encoding note).**
   - `.zenodo.json`, `CITATION.cff`, `LICENSE`, `.gitattributes`, `.gitignore`, `review.md`, and `lean-certification-plan.md` are internally consistent and candid about informal status, C1 intake-only Lean status, and open `BPP` vs `BQP`.

---

### 3. Resources and Reproducibility Audit

#### A. `fixed-triple-reduction` Mathematical & Algorithmic Costs
- **Ideal construction (`echo_word` / `compile_circuit`):**
  - Target width $N = 6 \lceil (n+1)/6 \rceil \ge n+1$, implemented exactly as `6 * ((data_wires + 6) // 6)` ([compiler.py]([local source reference])). Wire `n` absorbs every logical single-qubit `H` in $U^\dagger Z_o U$ an even number of times ($H_n^{2k} = I_n$).
  - Ideal gate lengths: `cnot` = 8 layers, `swap` = 24, `paired_h` = 30, `full_h` = $15N$, `single_ccz` $\le 30N + 162$. Total ideal length $S_0 = O(N(s+1))$ and inverse count $M \le S_0$.
- **Integer recurrence and bit complexity (`recurrence_period`):**
  - On one triple, $J = H^{\otimes 3}\mathrm{CCZ}$ acts as $W$ on $\operatorname{span}(u,v)^\perp$ (hence $J^2 = I$ there) and as a 2D rotation on $\operatorname{span}(u,v)$ with $\cos(2\theta) = -3/4$.
  - $a_0=2, a_1=-3, a_{j+1} = -3a_j - 4a_{j-1}$ satisfies $a_j / 2^j = 2\cos(2j\theta)$ by exact cosine-addition induction.
  - Testing $(2\cdot 2^j - a_j)K^2 \le 2^j$ checks $\|J^{2j}-I\|^2 = 2 - 2\cos(2j\theta) \le 1/K^2$.
  - Pigeonhole over $\lceil 2\pi K \rceil$ intervals gives $1 \le j \le \lceil 2\pi K \rceil \le 7K$ for all $K \ge 1$.
  - Working integers $a_j, 2^j, K^2$ have $O(j + \log(K+1)) = O(K)$ bits. For $K = 16bM = O(N^2(s+1))$, the search takes $O(K^2 \log K)$ (conservatively bounded as $O(K^3)$ in `manuscript.tex`) bit operations, which is polynomial in $(N, s)$.
- **Explicit vs. run-length output & telescoping:**
  - `compile_circuit` emits a compact run-length list `[(edit, repetitions), ...]` of length $S_0$ (e.g., 712 runs for a single 3-bit Toffoli), while `expand_runs` streams all $L \le S_0 + 224bM^2 = O(N^3(s+1)^2)$ explicit layers ($7,152,220$ layers for that Toffoli at `error_denominator=16`). Explicit output size is $O(N + L\log N)$ bits, polynomial in $(N, s)$ for fixed denominator $16$.
  - Tensor telescoping ($\|B^{2j}-I\| \le b\|J^{2j}-I\| \le b/K$) and product telescoping ($\le M b / K = 1/16$) bound $|A(V_{\text{forward}}) - (1-2p)| \le 1/16$.
- **Static check of `fixed-triple-reduction/verify.py`:**
  - `check_recurrence` verifies $\|J^{2k}-I\|^2 \le 1/D^2$ for 8 denominators `(1, 2, 3, 7, 16, 31, 64, 127)` using the exact integer Gram identity $2G^2 = \operatorname{tr}(G)G$ (valid since $J^{2k}-I$ is a 2D rotation-minus-identity on $\operatorname{span}(u,v)$ and zero on its 6D complement, so $G$ has two equal nonzero eigenvalues $\operatorname{tr}(G)/2$).
  - `check_gate_columns` verifies all 64 columns each of `cnot(6, 4, 1)`, `paired_h(6, 1, 4)`, and `single_ccz(6, (5, 0, 3))` with exact global phases, canceling common integer divisors via `gcd`.

#### B. Companion `parity-history-sampling` Static Verification (Resource/Reproducibility Interface)
- **Bareiss leading-minor test (`positive_definite`, [parity-history-sampling/verify.py]([local source reference])):** Fraction-free Bareiss elimination checks each unpivoted leading principal minor `work[k][k] > 0` in order $k = 0, \dots, 7$, asserting exact divisibility `remainder == 0` by the previous positive minor. Because Sylvester's criterion tests leading minors sequentially and aborts immediately when any leading minor is $\le 0$, omitting row/column swaps is mathematically required and division by zero cannot occur. Independently cross-checked against 200 brute-force permutation determinants (`direct_determinant`) for $n \in \{1, 2, 3, 4\}$.
- **Matrix denominator/scaling & pruning exhaustiveness ([parity-history-sampling/verify.py]([local source reference])):** Starts at $R = J_8, d = 8$, multiplies $d$ by $8$ per row, asserts symmetry and $\operatorname{tr}(R) = d$ at every node, tests $32R - d I_8 \succ 0$, and enforces $m_t \cdot m_{t-1} = 1 \pmod 2$. Since parity dephasing and unitary conjugation are unital positive maps, any subtree rooted at a node with $\rho \succ I_8/32$ stays strictly above $I_8/32$, making pruning sound. All $2,291$ matrix checks exhaust the $7 \cdot 4^7 = 114,688$ schedules with `0` unresolved prefixes after row 8.
- **Compiler compatibility:** `edit_masks` in `fixed-triple-reduction/compiler.py` enforces that parallel edits (`len(masks) > 1`) lie inside distinct triples, supporting the companion paper's parallel internal edits (`P, P^{-1}`) while `compile_circuit` emits only single edits per layer for Theorem 1.

---

### 4. Findings Summary & Residual Limitations

| Severity | Component / Reference | Finding |
| :--- | :--- | :--- |
| **Low (Cosmetic)** | [README.md]([local source reference]), [README.md]([local source reference]), [parity-history-sampling/README.md]([local source reference]) | Double/triple-encoded UTF-8 mojibake (`Ã‚Â·` for middle dot `·`, and `Ã¢Ë†â€™` for minus sign `−` in companion README). Does not affect LaTeX manuscripts, PDFs, or code. |
| **Info (Scope)** | [verify.py]([local source reference]), [README.md]([local source reference]) | `apply_word` and `literal_path_sum` share the `phase_bit` helper; `check_gate_columns` tests one wire tuple per gate on $N=6$ (not arbitrary permutations or $N>6$); and precision-16 forward words (e.g., 7.15M layers for a single Toffoli) are not propagated end-to-end in `verify.py`. All disclosed in `README.md`; general claims rely on the written proofs. |
| **Info (Input Model)** | [manuscript.tex]([local source reference]), [lean-certification-plan.md]([local source reference]) | Theorem 1 requires the source circuit width $n$ to be polynomially bounded in the explicit input size (e.g., unary/explicit wire specification or $n$-bit classical input); `lean-certification-plan.md` properly captures formalizing the explicit real-circuit input model as a future requirement. |
| **Info (Metadata / External)** | [.zenodo.json]([local source reference]), [CITATION.cff]([local source reference]), [manuscript.tex]([local source reference]) | Reserved DOIs (`10.5281/zenodo.24623150`, `10.5281/zenodo.24623152`) and proposed GitHub URLs are pre-release identifiers, not public-publication evidence. `arXiv:2609.34659` and `1503.07525` web lookups hit HTTP 503; `git` CLI was absent in the environment so frozen commit hash `4f60daa8e8f2ee7350926966b9b2ad8aaeec7a1e` was not re-checked via Git. |

**Residual Limitations:**
1. Asymptotic bounds ($O(N^3(s+1)^2)$ explicit output, $O(K^3)$ conservative search bit ops, universal gate-identity correctness across all $N=6k$ and wire permutations, and global $1/16$ telescoping error) are established by the written informal proofs rather than machine-checked formalization (`lean-certification-plan.md` is C1 intake only).
2. `PromiseBQP`-completeness relies on standard external theorems (real-gate universality \cite{aharonov}, amplification, and Solovay–Kitaev constant-arity controlled-gate synthesis \cite{sk}); as noted in `lean-certification-plan.md`, any unformalized import remains an assurance obligation.
3. In the companion `parity-history-sampling` paper, the standalone second-moment theorem ($2^{b(L-10)}$) is independent of `fixed-triple-reduction`, while the arbitrary amplified quantum-decision corollary depends directly on `fixed-triple-reduction`'s ideal formal-inverse word and recurrence.

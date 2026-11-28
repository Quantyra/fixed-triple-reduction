> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

The supplied manuscript is in hand. Next I will pull the cited propositions and theorem statements, then test the compiler’s scope against those texts.Theorem 25 is present in the arXiv HTML. I am reading its proof and Montanaro’s Propositions 7 and 8 in full so the comparison is to those statements, not to their abstracts.**GO-WITH-NOTES.** The compiler’s stated bounds hold under hand checking of the proof. The fixed full cubic cover is a real restriction of the cited normal forms, and it is not Theorem 25 of Aaronson–Ambainis. Ordinary BPP versus BQP stays open. This is not peer review and not a certification.

## Scope and operations

Reviewed object: the fixed-triple compiler manuscript and its public wrappers, candidate `6005078dcaceb51fb0da21d6f8eecb568642d712`, text as supplied in the request. The frozen `manuscript.tex` opening and `compiler.py` tail match that text. I did not recompute the supplied SHA256 values and I did not run Git.

Lens: adversarial scope and prior work only.

Performed: read the supplied manuscript, `compiler.py`, `verify.py`, README, and citation metadata; hand-checked the gate identities, path sum, recurrence, error budget, and promise gap; fetched primary pages listed below.

Not performed: `python verify.py`, any other local command, file edits, Git writes, Lean, Lake, SSH, subagents, publication, or messaging. Nothing below is an author-side checker result. The 192 columns, 7 path sums, 8 return times, and 5 echo fixtures in `verify.py` were read and not executed.

Primary pages actually opened:

- Montanaro, arXiv:1607.08473, ar5iv HTML, Propositions 1, 7, and 8.
- Aaronson–Ambainis, arXiv:1411.5729v1 HTML and the arXiv PDF text around Theorem 25, plus the same paper’s Theorem 26.
- Aharonov, arXiv:quant-ph/0301040v1 HTML, Definition 3 and Theorem 2.
- Pashayan–Wallman–Bartlett, arXiv:1503.07525, ar5iv HTML (PRL 115, 070501).
- Neighbor searches recorded below. No miss is a novelty certificate. SICOMP and IOP typeset PDFs were not opened; numbering below is the arXiv text.

## What is claimed

Theorem 1: from a real circuit on `H`, Toffoli, and `X`, a uniform deterministic polynomial-time map produces width `N` (smallest multiple of 6 at least `n+1`) and an explicit forward word `V` of layers `BE`, with `E` equal to `I`, one `Z`, or one `CZ`, such that `|A(V)-(1-2p)| ≤ 1/16`. The promise problem `A ≤ -1/2` versus `A ≥ 1/2`, negative side accepting, is PromiseBQP-complete under deterministic polynomial-time many-one reductions. The path polynomial has every variable in exactly one cubic, including both boundary rows. BPP versus BQP is left open.

The sampling manuscript is not the target. Its second-moment bound does not use this compiler. Its padded decision claim does: it imports this 1/16 replacement. Those two pieces stay separate below.

## Hand checks that succeeded

**CNOT gadget.** For control `i`, ancilla `j`, target `k`, `C = CZ_{ij}` and `T = H_j CNOT_{j→k} H_j`. On the control-0 subspace `C` is idle and `T^2 = I`. On the control-1 subspace `C` acts as `Z_j`, and `Z_j T Z_j T = X_k`. So `CTCT` is computational `CNOT_{i→k}`, ancilla restored, global phase `+1`. The sentence “in the chosen endpoint bases” does not itself finish this calculation. The identity is the computational one the rest of the proof needs.

**Paired Hadamard.** With `C = CZ` and `T = (H⊗H) CZ (H⊗H)`, the matrix element is `(CTC)_{x,y} = (1/2)(-1)^{x_1 y_2 + x_2 y_1}`, which is `SWAP (H⊗H)`. One extra `SWAP` leaves `H⊗H`. Same identity family as Aaronson–Ambainis Figure 2, routed here through `B` and `B^{-1}`.

**One arbitrary CCZ.** Shear `x_0 ← x_0+x_3` changes only two triple monomials. Their symmetric difference is exactly `x_3 x_1 x_2`. At most three swaps move any ordered triple onto sites `(3,1,2)`. This needs two triples, hence `N ≥ 6`, which the width rule gives.

**Disjoint cover.** For `V = (HDE_L)⋯(HDE_1)` and `A = ⟨0|V|+⟩`,

`A = 2^{-N(L+1)/2} ∑ (-1)^{P}`, `P = ∑_t (C(x^t)+e_t(x^t)) + ∑_{t<L} x^t·x^{t+1}`.

Each bit of each of the `L` rows sits in one triple monomial. Edits have degree at most 2. Time edges are bilinear. First and last rows are included. A cross-triple `CZ` links triples only at degree 2.

**Inverse removal.** On one triple, `cos(2θ) = -3/4`, `a_0 = 2`, `a_1 = -3`, `a_{j+1} = -3 a_j - 4 a_{j-1}`, and `a_j/2^j = 2 cos(2jθ)`. The test `(2·2^j - a_j) K^2 ≤ 2^j` is the squared chord of `J^{2j}-I`. Pigeonhole on `⌈2πK⌉` arcs gives a hit with `j ≤ 7K`. Replacing each of `M` copies of `B^{-1}` by `B^{2j-1}` with `K = 16 b M`, tensor telescoping gives `‖B^{2j}-I‖ ≤ b/K = 1/(16M)`, and the product telescopes to operator-norm error at most `1/16`. Expanded length `O(N^3 s^2)` is polynomial. `compiler.py` uses `period - 1 = 2j-1` zero-edit repetitions and the same `K`.

**Gap.** For `p ≤ 1/6` or `p ≥ 5/6`, `|1-2p| ≥ 2/3`, so `|A| ≥ 2/3 - 1/16 = 29/48 > 1/2`. The sign cannot flip, and both images sit inside the promise. Aharonov’s Definition 3 and Theorem 2 give `{Toffoli, H}` computational universality with polylogarithmic overhead in `(n, t, 1/ε)`, which is polynomial, after the Bernstein–Vazirani real qubit. Choosing `ε` below the amplified gap is part of that definition; the manuscript cites it and does not rewrite the `ε` arithmetic.

**Membership.** `A` is real. A Hadamard test of controlled `V H_N` estimates it. Constant-arity controls keep the cost polynomial in the explicit word. Constant shots separate `≤ -1/2` from `≥ 1/2` on promised instances.

No counterexample turned up for: one cubic per variable, boundary rows, a single `Z`/`CZ` per layer, the closed 1/16 budget, or sign preservation at the stated thresholds.

## Prior work

Montanaro, arXiv:1607.08473, matches the manuscript’s three citations.

- Proposition 1: `⟨0|C|0⟩ = gap(f_C)/2^{h/2+ℓ}` for `{H,Z,CZ,CCZ}` with Hadamard columns at both ends.
- Proposition 7: exact `gap(f)` stays #P-hard when each variable occurs in at most 3 terms, by inserting `H^2` between gates. That is an occurrence bound, not a fixed partition into one cubic each.
- Proposition 8: additive approximation of `gap(f)` to `(1/3)·2^{(n+w(f))/2}` is BQP-hard. That denominator is the circuit normalization of Proposition 1. The proof uses arbitrary `{H,Z,CZ,CCZ}` circuits, not a frozen cover.

Aaronson–Ambainis, arXiv:1411.5729, Theorem 25, as cited: explicit polynomial-fold Forrelation is PromiseBQP-hard, and the reduction’s phases are `(-1)^C` with `C` one product of at most three bits (or the constant 1). Global Hadamards sit between those phases. Selective Hadamards are the three-`CSIGN` gadget plus a label swap. Degree at most 2 makes the problem Clifford.

The same paper’s Theorem 26 is the closer statement and is not mentioned. It allows each phase to be `(-1)^p` for a degree-3 polynomial: several `CCSIGN`s in one layer, multiplied together, plus quadratic gadget terms. Cubics may overlap. Blocks are chosen by the source circuit. Empty phases are allowed, including at the boundary, to cancel Hadamards.

Dawson, Haselgrove, Hines, Mortimer, Nielsen, and Osborne, arXiv:quant-ph/0408129, already equate Toffoli–Hadamard amplitudes with solution counts of degree-at-most-3 polynomials. Montanaro credits that correspondence. The manuscript’s attribution of the clean `{H,Z,CZ,CCZ}` form to Montanaro’s Proposition 1 is fair.

Pashayan, Wallman, and Bartlett, arXiv:1503.07525, Equations (8)–(11): an unbiased quasiprobability estimator has range governed by the `ℓ1` negativity, and Hoeffding then upper-bounds the number of samples for that estimator. The optimal trajectory distribution minimizes that estimator’s variance. This is not a lower bound on every algorithm that outputs a sign.

Neighbor search, and its limit: queries on a mandatory cubic on every triple of a fixed partition, plus a degree-at-most-2 edit, global Hadamards, and a BQP decision compiler, did not return that normal form. Hits that are easy to confuse with it:

- arXiv:2609.34659 writes structured Fourier layers whose nonlinear parts are disjoint AND/Toffoli blocks, then invokes the Aaronson–Ambainis partial-to-full Hadamard conversion. The bias identity there is exact. Blocks are the source circuit’s parallel gates, not a mandatory occupied partition, and there is no cosine replacement of inverses. Pattern search of the HTML, not a full reading.
- arXiv:2610.01024 and the transversal-CCZ code papers count or implement disjoint `CCZ`s as resources. Different claim.
- IQP sampling hardness (Bremner–Jozsa–Shepherd and Montanaro’s discussion of it) is about output distributions of diagonal degree-3 circuits, not this promise problem.

So the occupied fixed cover is not Proposition 8, not Theorem 25, and not Theorem 26. Theorem 25’s “moreover” clause really is one monomial. Theorem 26 already allows many cubics per layer, so a comparison that stops at Theorem 25 makes the distance look larger than the distance inside the cited paper. The remaining constraint is still substantive: the cubic part is the same complete disjoint `D` on every layer, boundaries included, and the only programmable gate is one `Z` or `CZ`. Completeness for that thinner set is not implied by completeness for arbitrary degree-3 phases. I do not certify that nobody has written this normal form under another name.

## Sampling quantifiers, without moving the compiler error

These are constraints on the companion corollary. They are not defects in Theorem 1.

**Predetermined schedules.** The uniform law `2^{-bL}` uses `m·m' = 1` and a schedule fixed before any outcome, even if the schedule is chosen after reading the whole word. Pulling the next `Z^{m'}` through `H` produces an `X^{m'}` that anticommutes with the previous `Z^m`, including under entanglement. I found no predetermined compatible schedule that breaks this. The companion’s adaptive example is outside that quantifier and is correct: odd parity of the first two bits of `|+⟩^{⊗3}`, trivial `CCZ` on that subspace, then `H^{⊗3}`, yields `(|000⟩-|110⟩)/√2`, so the same mask returns even parity with certainty. That mask also has dot product 0 with itself, so it is not a legal successive pair.

**Optimal `q`.** Cauchy–Schwarz gives `∑ |c_h|^2/q(h) ≥ (∑ |c_h|)^2` for every positive `q`, with equality at `q ∝ |c_h|`. The operator lower bound `ρ ≽ 32^{-b} I` is preserved by later parity dephasing plus a unitary, because those maps are unital and positive. No continuation and no proposal inside the definition undercuts `2^{b(L-10)}`.

**Why the second moment is not a decision or sample lower bound.** The quantifier is the random variable `c_h/q(h)` for one full history. Three procedures sit outside it.

1. A Hadamard test estimates the coherent sum `A` to constant additive error with `O(1)` quantum shots. The exponential second moment can coexist with `|A| ≥ 29/48` because the histories cancel.
2. A grouped estimator that sums `c_h` over blocks is not of the form `c_h/q(h)`. One block equal to the whole space is `A` itself.
3. The eight masks `4,3,0,6,6,3,5,4` are public, and a long zero-edit run is the approximate inverse. Deleting the prefix and its formal inverse is a polynomial-time symbolic reduction to the unpadded compiler word. The decision gap is already PromiseBQP-complete without the prefix. Padding inflates this estimator’s second moment. It does not add a separate decision hardness, and stripping it does not erase Theorem 1.

Pashayan–Wallman–Bartlett supply the signed-sum versus absolute-mass distinction and an upper bound for one estimator. They do not promote `2^{b(L-10)}` to a general lower bound. The companion already says so. That hedge matches the quantifiers.

**Signed-gap transfer.** The 1/16 budget keeps an amplified bias inside `±1/2`. For the padded corollary this remains true when `M` counts inverses in the whole padded word before `K = 16 b M`, which is what the companion writes. Counting only the unpadded inverses and then appending the prefix inverse would be a different construction; the companion does not do that. A failure of the compiler’s replacement would falsify the padded amplitude claim and would leave the certificate, tensor step, and second-moment inequality alone.

## Findings

| Severity | Finding | Source |
| --- | --- | --- |
| None | Theorem 1’s operator error, path cover, width rule, and `29/48` margin match the proof and `compiler.py`. | Hand algebra above |
| Minor | Lemma on `CNOT` stops at “endpoint bases.” The computational, phase-free identity is true and is load-bearing for `SWAP`, paired `H`, and `CCZ`. | Manuscript lemma; calculation above |
| Minor | The comparison paragraph is accurate for Theorem 25 and for Montanaro 1, 7, 8. It does not mention Theorem 26, the nearest degree-3 layer form in the same reference. The fixed cover is still not that theorem. | arXiv:1411.5729, Theorems 25 and 26 |
| Note | `verify.py` checks ideal echoes and one loose forward replacement at denominator 2 (`squared` Euclidean distance `≤ 1/4` on a 3-symbol word). It does not check a compiled logical amplitude at error `1/16`. I did not run it. The 1/16 claim rests on the proof. | `verify.py`, `check_echo` |
| Note | Aharonov is the right universality citation. The manuscript does not spell “approximate to `ε` smaller than the amplified gap, then compile.” Definition 3 already includes efficient approximation. | quant-ph/0301040, Def. 3, Thm. 2 |
| Note | No searched hit states this mandatory cover. That is not a priority or novelty proof. arXiv:2609.34659 is the nearest partial neighbor I opened. | Searches above |
| Note | Second-moment exponentiality does not lower-bound decision or general sample cost. Padding is syntactically removable. Optimal `q` and predetermined schedules do not break the estimator bound as stated. | Companion theorem; PWB Eqs. (8)–(11) |

## Bottom line

The bounded compiler claim is in shape for a preprint: explicit forward word, additive `1/16`, constant two-sided margin, PromiseBQP-completeness of this promise problem, and an occupied disjoint cubic cover that the cited theorems do not already state. The notes to keep visible are the unfinished `CNOT` sentence, Theorem 26 as the nearer Aaronson–Ambainis form, the checker’s distance from the `1/16` logical claim, and the rule that the sampling second moment does not travel into a classical decision lower bound. Nothing here says BPP equals BQP, or the contrary.
> Actual provider-native AI review. Only operator workspace paths are redacted. Full original report/runtime hashes are retained; the verdict covers the stated lens, not missing reviewers or formal certification.

The correction recheck is limited to what changed in the fixed-triple packet. I will read those sources and check the new 1/100 and 1/50 clause against the operator-norm promise argument, reusing the earlier literature checks only where the bytes are the same.**GO.** No unresolved actionable finding remains in this lens inside the declared informal-preprint contract. The new pre-amplification budget is a sufficient separation condition, and Theorem 1 is unchanged. Ordinary BPP versus BQP stays open. This is not Lean certification, human peer review, or a novelty certificate. The three-lens release is still pending AGY; the quota failure is not a scientific verdict.

## What changed, and what was checked

The mathematical change is one paragraph in `manuscript.tex`, carried into the four-page PDF. It now requires total operator-norm error at most \(1/100\) for the real-circuit approximation, before source amplification, and states that the outcome probability then moves by at most \(1/50\). `review.md` records that correction and does not infer a GO. `evidence/precision-correction-v1.0.1.json` is Root’s rebuild receipt. I did not recompute hashes or run Tectonic. The TeX I read matches the packet text, and the rendered clause appears on page 1 and continues cleanly onto page 2.

`compiler.py` still sets the default error denominator to 16 and takes \(K\) to be that denominator times \(b=N/3\) times the number of formal inverses. The recurrence test is the same squared-chord test, with \(1\le j\le 7K\). Those functions were re-read. The finite checker was not re-executed, so the earlier inventory of 1,408 phase checks and the other small correspondences is not freshly certified here.

## The corrected budget

Let \(\lVert U-\widetilde U\rVert\le\varepsilon=1/100\). For a unit input, the output vectors \(\lvert\phi\rangle\) and \(\lvert\chi\rangle\) satisfy \(\lVert\lvert\phi\rangle-\lvert\chi\rangle\rVert\le\varepsilon\), so \(\operatorname{Re}\langle\phi\mid\chi\rangle\ge 1-\varepsilon^2/2\). Their trace distance is
\[
\sqrt{1-\lvert\langle\phi\mid\chi\rangle\rvert^2}\le\varepsilon\sqrt{1-\varepsilon^2/4}<1/100.
\]
Any acceptance probability, including a single output bit, moves by at most that distance, hence by at most \(1/100\), and therefore by at most the stated \(1/50\).

The standard promise is acceptance at least \(2/3\) or at most \(1/3\), a gap of \(1/3\). Half of that gap is \(1/6\). Since \(1/50<1/6\), a shift of \(1/50\) leaves the yes case at least \(2/3-1/50\) and the no case at most \(1/3+1/50\). The difference is \(1/3-1/25=22/75>0\), so the cases stay separated even if the probability bound is achieved. Amplification is then applied to that real circuit. The remaining gap is a positive constant, so finitely many source-model repetitions reach \(p\le 1/6\) or \(p\ge 5/6\). The compiler bound is unchanged: \(\lvert A(V)-(1-2p)\rvert\le 1/16\), and \(\lvert A\rvert\ge 2/3-1/16=29/48\).

Aharonov’s Definition 3 gives computational universality of \(\{T,H\}\) with polylogarithmic overhead in \((n,t,1/\varepsilon)\). Definition 2 is operator-norm approximation, and Theorem 2 replaces each \(\Lambda(P(i))\) by four real gates and one shared qubit exactly. The real representation preserves operator norm, so an operator-norm budget of \(1/100\) on that simulation is a valid choice. “Polynomial overhead” in the manuscript is the weaker true statement. The \(1/32\) membership synthesis is a separate constant and still leaves a constant Hadamard-test gap.

## Prior work reused, and the companion sentence that was rechecked

The fixed-triple citations of Montanaro’s Propositions 1, 7, and 8, Aaronson–Ambainis Theorems 25 and 26, Vasconcelos Section 9, Dawson et al., and Dawson–Nielsen are unchanged. Those page checks from the prior review are reused on that basis. I reopened Aharonov because the new numerical budget depends on it.

On the supplied sampling manuscript, Montanaro’s Section 3.1 does contain the degree-2 claim: Ehrenfeucht–Karpinski give a polynomial-time algorithm for the gap of a degree-2 polynomial, and the same subsection records an \(O(n^3)\) stabilizer evaluation. The sentence that a fixed \(L>10\) makes \(2^{b(L-10)}\) grow exponentially with \(b\) matches the displayed bound. I did not re-derive the sampling certificate.

## Sampling boundary

The raw second-moment bound does not use this compiler. The decision import does. The supplied companion text still pads the ideal word, counts every formal inverse in that padded word, and then invokes the same \(1/16\) telescoping. The new \(1/100\) step sits before amplification and does not change that import. Coherent grouping, adaptive masks, and algebraic removal of the prefix remain outside the estimator.

## Intrinsic scope

- The artifact is an informal preprint with finite executable checks.
- Completeness is for a gapped promise problem. The target is not asserted to be total.
- Aharonov and Dawson–Nielsen are imported. Aharonov’s real simulation uses one shared extra qubit. The \(1/50\) figure is a valid loose upper bound; trace distance gives the stronger \(1/100\).
- A variable precision denominator makes the length polynomial in the denominator’s value. The stated theorem fixes the denominator at 16.
- This pass did not recompute SHA-256 values, run `verify.py`, or recheck journal typeset pages. Root’s isolated rebuild receipt is Root’s evidence.
- Absence of a closer prior paper is not a novelty proof.

## Operations

Read `manuscript.tex`, the four PDF pages, `review.md`, the precision receipt, and the compiler’s recurrence and run-length schedule. Reopened the arXiv HTML for quant-ph/0301040 and for Section 3.1 of 1607.08473. No shell, Git write, subagent, install, or publication.
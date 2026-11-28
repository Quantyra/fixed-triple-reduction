> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

The review target is the frozen fixed-triple compiler. I will read that copy and the cited primary statements directly, and I will not treat the earlier GO note as a verdict.**GO-WITH-NOTES.** No publication-blocking defect remains in the fixed-triple compiler. Theorem 1’s signed-bias bound, mandatory cubic cover, explicit length, and PromiseBQP completeness stand on the written argument. Ordinary BPP versus BQP remains open. This is an informal mathematical review, not human peer review, Lean acceptance, or a novelty certificate.

## Scope and what was actually done

Reviewed the immutable copy at `[private review workspace]\release-candidate\fixed-triple-reduction` for frozen candidate `a5ffb09c3908ba326f7af93f7dc22a36d98bd586`. The original tree was not opened and nothing was written. Files read: `manuscript.tex`, `manuscript.pdf`, `compiler.py`, `verify.py`, `README.md`, `lean-certification-plan.md`, `review.md`, `CITATION.cff`, `.zenodo.json`. The git id and the supplied SHA-256 strings were not recomputed: this invocation used no shell, no Git, no Python process, no Lean, and no subagents.

Primary pages actually fetched: Montanaro arXiv:1607.08473 (Propositions 1, 7, and 8), Aaronson–Ambainis arXiv:1411.5729 HTML (Theorems 25 and 26 and their proofs), Aharonov quant-ph/0301040 (Definition 3 and Theorem 2), Vasconcelos arXiv:2609.34659 (Section 9 and the Section 1.2.4 overview), Pashayan–Wallman–Bartlett arXiv:1503.07525, Dawson et al. quant-ph/0408129. Further searches covered fixed or mandatory cubic covers, global-control and fixed-rule universality, and disjoint CCZ layers. The SIAM PDF of Aaronson–Ambainis was not opened. Missing hits are not evidence that the normal form is new.

`review.md` is an audit record. Its earlier GO-WITH-NOTES was not treated as an instruction. Reserved DOI `10.5281/zenodo.24623150` and the proposed GitHub URL were not treated as public-publication evidence. The sampling manuscript was used only as an import boundary.

## Disposition of the revisions

**Explicit length and precision.** With \(M\le S_0=O(N(s+1))\) formal inverses, \(K=16bM\), and \(j\le 7K\), the forward length is at most \(S_0+224bM^2\), hence \(O(N^3(s+1)^2)\). Replacing 16 by a denominator \(D\) makes \(K\) and the length polynomial in the integer \(D\), not in the bit length of \(D\). The fixed theorem uses \(D=16\), so that dependence does not disturb polynomial time. The README states the same bound.

**Membership synthesis.** For an ideal real amplitude, acceptance on the Hadamard-test ancilla is at least \(3/4\) when \(A\le -1/2\) and at most \(1/4\) when \(A\ge 1/2\). An implemented unitary within operator norm \(1/32\) moves \(A\) by at most \(1/32\), leaving acceptance probabilities separated by \(47/64\) and \(17/64\). A constant number of repetitions preserves a constant gap. Aharonov’s computational universality supplies the real-gate reduction with polylogarithmic overhead in his Definition 3; Dawson–Nielsen supplies the synthesis citation. Neither import is re-proved in the manuscript. The Lean plan correctly leaves them as obligations.

**CNOT phase.** The chronological word is operator \(TCTC\). On a control bit \(u\) and an \(X\)-basis target bit \(v\), both \(CTCT\) and \(TCTC\) act on the auxiliary as \((-1)^{uv}I\). The auxiliary returns to itself and the global phase is \(+1\), which is exactly \(\mathrm{CNOT}\). Three such gates are a phase-\(+1\) swap. The code’s \((\texttt{diagonal}+\texttt{x\_diagonal})\times 2\) is \(TC\), repeated, so the implemented order matches the repaired sentence.

**Paired Hadamard and cubic extraction.** Direct expansion gives \((CTC)_{x,y}=\frac12(-1)^{x_1 y_2+x_2 y_1}\), so \(CTC=(H\otimes H)\mathrm{SWAP}\) and \(\mathrm{SWAP}\cdot CTC=H\otimes H\). The shear \(S:x_0\leftarrow x_0+x_3\) satisfies \(SDS D\ket{x}=(-1)^{x_3 x_1 x_2}\ket{x}\). Every other cubic cancels. That is an exact CCZ on sites \((3,1,2)\), length \(O(N)\).

**Inverse removal.** \(\cos(2\theta)=-3/4\), \(a_j/2^j=2\cos(2j\theta)\), and the integer test is the squared chord. For \(K=1\) the recurrence first succeeds at \(j=3\), and the chord of \(6\theta\) is about \(0.93\le 1\). Pigeonhole on \(\lceil 2\pi K\rceil\) arcs gives some \(j\le 7K\). Tensor and product telescoping then give total error \(Mb/K=1/16\). Amplified sources with \(p\le 1/6\) or \(p\ge 5/6\) land at magnitude at least \(29/48>1/2\).

**Path sum.** For \(L=1\) and \(L=2\) the prefactor \(2^{-N(L+1)/2}\), the final bra \(\bra{0}\), and one cubic on every row, including both boundaries, match the displayed formula. A degree-at-most-2 edit cannot cancel a cubic over \(\mathbb F_2\).

**Theorem 26 and Vasconcelos.** The frozen text and the PDF both discuss Aaronson–Ambainis Theorem 26 and Vasconcelos Section 9. Those citations match the sources read below.

**Zero-edit handling.** `INVERSE = -1` is distinct from edit `0`. Each inverse becomes exactly \(2j-1\) copies of the identity edit. The expanded diagnostic is the short word \([\mathrm{INVERSE},6,\mathrm{INVERSE}]\) at denominator 2, with squared Euclidean tolerance \(1/4\). That design matches the operator-norm budget. It was not executed here.

**Padding timing.** The compiler fixes \(M\) as the inverse count of the word it is given, then chooses \(K\). Padding has to be inside that word before the count. The compiler theorem has no separate padding step. The sampling paper’s instruction to count the padded word first is the correct use of this rule.

## Prior work

The restricted form is a real strengthening. It is not the theorem already stated in the cited papers.

Aaronson–Ambainis, arXiv:1411.5729 HTML, Theorem 25: explicit polynomial-fold Forrelation is PromiseBQP-hard, and each produced phase is \(1\), a single quadratic, or a single cubic monomial. The Hadamard gadget is three CSIGN layers whose swap is tracked by relabeling, with one dummy wire. Layers routinely leave most variables out of every cubic. Theorem 26: depth-\(d\) \(\{H,\mathrm{CCSIGN}\}\) reduces to \(2d+1\) phases, each an arbitrary degree-3 polynomial, and the CCSIGN factors in one layer may overlap. Neither theorem requires one fixed triple partition, occupied in every row, with edits of degree at most 2.

Montanaro, arXiv:1607.08473. Proposition 1 is the circuit-to-one-polynomial correspondence \(\langle 0|C|0\rangle=\mathrm{gap}(f_C)/2^{h/2+\ell}\). Proposition 7 is #P-hardness of exact gap for degree-3 polynomials in which each variable occurs in at most three terms. Proposition 8 is BQP-hardness of additive approximation to scale \(\frac13\cdot 2^{(n+w(f))/2}\). Those are occurrence and normalization statements about a general cubic, not completeness of this cover.

Vasconcelos, arXiv:2609.34659, Section 9. A structured phase is linear terms plus Boolean functions on pairwise disjoint blocks. The blocks come from the gates present in that layer, and the allowed block families include bounded AND, unbounded AND, threshold, and parity. Hadamards may initially be partial. The scalar Forrelation value equals \(1-2p\) exactly. The blocks need not be the same cubic partition in every row, and they need not cover every wire.

Neighboring results that do not state this theorem: Dawson et al., quant-ph/0408129, on H+Toffoli path sums; Aharonov, quant-ph/0301040, Theorem 2, computational universality of Toffoli+Hadamard; global-control universality in the Lloyd and Fitzsimons–Twamley line; fixed clocked or translation-invariant simulators, including architectures whose program is classical basis data; IQP, which is one diagonal layer; T-count bounds for one disjoint CCZ layer. Searches for a mandatory fixed cubic cover plus programmable Z/CZ and a \(1/16\) signed-bias compiler did not return a statement of Theorem 1. That failure does not certify novelty. The manuscript’s sentence that it claims a restricted representation, and not priority for every related normal form, matches these sources.

One non-blocking looseness: the manuscript calls \(CTC\) followed by an explicit swap “the paired-Hadamard gadget used in the explicit Forrelation construction.” Aaronson–Ambainis Figure 2 and the identity under Theorem 25 are three CSIGN layers equal to \(\mathrm{SWAP}\cdot H^{\otimes 2}\), with the swap recorded by relabeling. The two-qubit phase identity is the same family. The circuits are not the same word.

## Adversarial checks that do not break Theorem 1

The compiler reads the whole source circuit and emits a nonadaptive word. That is the claim. History-adaptive parity schedules are a sampling-paper quantifier, not a hypothesis of Theorem 1.

The constant margin \(29/48>1/2\) is an amplitude promise. It does not assert a constant-sample classical estimator. An exponential absolute mass of history contributions is compatible with a constant signed sum, because the signed sum can cancel. The compiler does not claim otherwise.

Optimal single-history proposals, grouped sums, and algebraic deletion of a later padding prefix are sampling-estimator questions. They are outside Theorem 1.

The code accepts several disjoint intra-triple edits. Theorem 1’s alphabet is one Z or CZ. The telescoping proof uses only that the edit is diagonal and commutes with \(D\). The single-edit theorem does not depend on the wider code path.

## Sampling boundary

The raw second-moment bound is not part of this theorem and was not re-proved or re-run. Pashayan, Wallman, and Bartlett bound the sample cost of a quasiprobability Monte Carlo estimator by negativity, the 1-norm of the signed weights. A large second moment for the estimator that draws one full history and returns \(c_h/q(h)\) says that this family remains expensive even for the optimal \(q\propto |c_h|\). It does not lower-bound coherent sums, history groupings, symbolic cancellation of a padding prefix, or every sign algorithm. A second moment by itself is also not a fixed-confidence sample-complexity lower bound. The sampling text already says this. A defect in the compiler would affect only the sampling paper’s amplified-decision corollary. No such defect was found. The corollary still has to count inverses on the whole padded word, and its parallel internal edits are the diagonal extension above, not a second copy of the single-edit theorem statement.

## Residual limitations

The Python checks were audited and not executed. Agreement of the seven path sums with Walsh evolution shares `phase_bit`; the 192 column expectations are independent of that helper. Those finite checks do not prove the asymptotic theorem. The README’s count of 7,152,220 layers for one Toffoli was not recomputed.

Aharonov and Solovay–Kitaev are cited imports. Ancilla return in the membership synthesis is not written out. The prospective Lean plan claims no certificate and forbids closing those imports with `sorry`.

The polynomial hides a large constant. That is cost, not a smaller big-O claim. Variable precision is polynomial in the denominator’s value.

The promise problem is not asserted to be a total language. No classical lower bound, and no separation or collapse of ordinary BPP and BQP, is proved or claimed.
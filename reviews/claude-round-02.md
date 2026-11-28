> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

# Independent final exact-source review: fixed-triple-reduction

**Candidate:** `4f60daa8e8f2ee7350926966b9b2ad8aaeec7a1e` (the supplied packet)
**Lens:** Proofs and quantifiers. Claude Opus 5.5, separate invocation.
**Verdict:** **GO-WITH-NOTES** for this lens. I found no publication-blocking mathematical defect. One citation-existence item (N3) is outside what I could check here. If no one can confirm it, it becomes a release-level blocker.

---

## 0. Operations and what this review is

- **What I did:** I read the supplied packet text and checked it by hand: algebra, index tracing through `compiler.py` and `verify.py`, and some hand arithmetic.
- **What I did not do:** I made no tool calls. I did not run `verify.py` or `compiler.py`, did no web or primary-literature research, did not read any files on disk, and made no edits. That follows your "no tools or commands in this packet-only invocation" instruction.
- **Plan mode:** Plan mode was active and only a Read tool was available, so I wrote no plan file. The report is inline.
- **What the evidence means:** Where I say "verified," I mean I re-derived it by hand in this review. Statements about checker output (192 columns, 7 path sums, and so on) are the author's claims; I did not reproduce them. This is not human peer review or formal certification. Reserved DOIs and proposed GitHub URLs are not evidence of publication. Ordinary BPP versus BQP remains **open**, and the manuscript says so correctly.

---

## 1. Real-circuit model, conventions, sign

- **Conventions:** B = H_N D, layer BE, products right-to-left, chronological lists. These are consistent between the manuscript and the code. In `verify.apply_word`, a forward row is `walsh(signs·v)` = H_N D E, and an `INVERSE` row is `signs₀·walsh(v)` = D H_N = B⁻¹. Both are correct.
- **Formal identities:**
  - E = B⁻¹(BE) is chronologically `[mask, INVERSE]`.
  - H_N E H_N = (BE)B⁻¹ holds because D is a diagonal involution that commutes with E. Chronologically it is `[INVERSE, mask]`.
  - Both match `diagonal` and `x_diagonal` in `compiler.py`. Verified.
- **Sign convention:** Negative means accept. A source with p ≥ 5/6 gives A ≤ −2/3 + 1/16 = −29/48 ≤ −1/2. A source with p ≤ 1/6 gives A ≥ 29/48. Verified.
- **Sign fixtures:** I recomputed the interference fixture by hand (H₀H₁H₂, CCZ, H₀ on |000⟩, output wire 0). It gives p = 1/4, so 1−2p = 1/2, which matches the asserted value. With the extra X, the result is −1/2. The Toffoli fixture with input `3` has p = 1, giving −1. All match.

## 2. Gate identities and global phases (Lemma 2): verified

- **CNOT:**
  - Z_i and X_k commute with both C = CZ_ij and T = H_N CZ_jk H_N, so the bits u (Z_i) and v (X_k) are conserved.
  - On wire j, C acts as Z^u and T acts as X^v. Both CTCT and TCTC equal (−1)^{uv}·I_j.
  - (−1)^{u·v}, with v the X-basis bit, is |0⟩⟨0|⊗I + |1⟩⟨1|⊗X_k. That is exactly CNOT_{i→k}, with wire j restored and global phase +1.
  - In the code, `cnot` runs C, T, C, T chronologically, i.e. the operator TCTC, with `middle` distinct from control and target. This is correct, and the revised text addressing the order reversal is accurate.
- **SWAP:** Three CNOTs, so phase +1.
- **Paired Hadamard:** T_{xy} = ½(−1)^{(x₁+y₁)(x₂+y₂)}. Multiplying by the CZ phases on both sides gives (CTC)_{xy} = ½(−1)^{x₁y₂+x₂y₁}. Composing with SWAP on either side gives exactly H⊗H, with positive prefactor. H on the other wires cancels inside T. Verified.
- **Exact D:** `[0] + full_h` is chronologically B then H_N, so the operator is H_N B = D.
- **Shear and isolated CCZ:**
  - S D S D has phase C(x) + C(Sx).
  - S changes only x₀, by adding x₃, which belongs to the other triple {3,4,5}. The only surviving term is x₃x₁x₂.
  - The code's choice of control 3, target 0 and middle wire 1 is consistent with this.
- **Relabeling:** I traced the `labels` bookkeeping for sites (5,0,3), the fixture used. It places them at positions 3, 1, 2, and the reversed list undoes the permutation. No placement disturbs an earlier one. CCZ is symmetric in any case.
- **Lengths:** O(1) for CNOT, SWAP and HH; O(N) for CCZ, coming only from the two copies of D. Verified.

## 3. Echo, both boundaries, reserved-wire cancellation: verified

- **Echo word:** In `compiler.py`, `echo` is chronologically G₁…G_s, Z_o, G_s…G₁. As an operator that is U^T Z_o U = U†Z_oU, since every logical step is a real involution as a whole operator. Its ⟨0|·|0⟩ element is (1−p) − p = 1−2p, with X-preparation included in U.
- **Reserved wire:** Each logical H is paired with H_n. Every other compiled logical operation acts as the identity on wire n. Auxiliary wires used inside the gadgets are restored *as operators*, so the tensor-product factorization is exact. Wire n carries H^{2h} = I, and wires n+1…N−1 carry the identity.
- **Boundaries:** The leading exact H_N maps |+^N⟩ to |0^N⟩. The final ⟨0^N| fixes x^{L+1} = 0, which kills the boundary dot product.
- **Width:** `width = 6·⌊(n+6)/6⌋` equals the smallest multiple of 6 that is at least n+1. This matches the theorem.

## 4. Inverse recurrence and error constants (Lemma 3, §3): verified

- **Plane analysis:**
  - With ⟨u,v⟩ = −1/√8, Ju = −v and Jv = u − 2⟨u,v⟩v.
  - The 2×2 matrix has trace 1/√2 and determinant 1, so cos 2θ = 2·(1/8) − 1 = −3/4.
  - W is a symmetric involution that swaps u and v, so it preserves the orthogonal complement. On that complement J = W, hence J² = I.
- **Pigeonhole bound:** With ⌈2πK⌉ arcs, each of length at most 1/K, there is a j ≤ ⌈2πK⌉ with chord ≤ arc ≤ 1/K. The bound ⌈2πK⌉ ≤ 7K holds for all K ≥ 1: for K = 1, ⌈2π⌉ = 7; for K ≥ 2, 2πK + 1 ≤ 7K.
- **Recurrence:**
  - Chebyshev gives c_{j+1} = −(3/2)c_j − c_{j−1}, so a_{j+1} = −3a_j − 4a_{j−1}, with a₀ = 2 and a₁ = −3.
  - The test (2·2^j − a_j)K² ≤ 2^j is exactly "squared chord ≤ 1/K²", because J^{2j} − I is normal.
  - `recurrence_period` matches this step for step (`scale` = 2^k, and it returns 2k).
- **Error constants:**
  - ‖B^{2j} − I‖ ≤ b/K by tensor telescoping, and ‖B^{2j−1} − B⁻¹‖ = ‖B^{2j} − I‖.
  - Product telescoping over M replacements gives total error ≤ Mb/K. With K = 16bM that is 1/16, and it bounds the signed amplitude including its phase.
  - The code uses `K = error_denominator·(width//3)·inverses` and replaces each inverse with `period−1 = 2j−1` copies of B. Verified.
- **`verify.check_recurrence` is independent of the shared phase helper:**
  - It builds the signed Walsh matrix directly.
  - The identity 2G² = tr(G)·G for the positive semidefinite Gram matrix correctly certifies that every nonzero eigenvalue equals tr/2.
  - It then compares tr·K² ≤ 2·scale².
  - This logic is sound. I did not execute it.
- **Hand check of the 7,152,220 figure:**
  - I counted the single-Toffoli ideal word by hand: S₀ = 712 letters, M = 354 inverses, so 358 forward letters.
  - Then 7,152,220 = 358 + 354·(2j−1) requires 2j−1 = 20,203 exactly, i.e. j = 10,102. That is below 7K = 79,296, with K = 11,328.
  - In double-precision hand arithmetic (2θ = arccos(−3/4) ≈ 2.41885840578), 10,102·2θ mod 2π ≈ −4.45×10⁻⁵, which is within 1/K ≈ 8.83×10⁻⁵.
  - So the README figure is internally consistent. I did **not** confirm that 10,102 is the *first* such j.

## 5. Uniformity, explicit length, bit cost: verified

- **Length:**
  - Output length is at most S₀ + 2jM ≤ S₀ + 224bM².
  - S₀ = O(N(s+1)): the leading H_N and each CCZ cost O(N), other gates cost O(1), and the echo doubles the count.
  - With M ≤ S₀ and b = N/3, the length is **O(N³(s+1)²)**.
- **Search cost:** The search runs at most 7K iterations on O(K)-bit integers, polynomial in K. K is itself polynomial in the explicit input, since width is given in unary or explicitly.
- **Precision parameter:** The statements that cost is polynomial in the *value* of the precision denominator (not its binary length) are correct and adequately disclosed.

## 6. PromiseBQP membership and completeness

- **Membership:**
  - The Hadamard test on controlled-(VH_N) gives Pr[ancilla = 1] = (1−A)/2. Since A is real, that is at least 3/4 or at most 1/4.
  - Synthesis error at most 1/32 in operator norm moves the probability by at most 1/16. That gives 11/16 versus 5/16, so a gap remains.
  - Controlled H_N factors into N controlled-H gates. Controlled-CCZ and the controlled edits are constant-arity gates. Solovay–Kitaev overhead is polylogarithmic. Correct.
- **Hardness:** The chain is: uniform family → Aharonov real conversion (an import) → amplification → compiler. It is correct.
  - **N1 (minor, wording):** The text says "Every total BQP language thereby reduces," but the theorem claims PromiseBQP-completeness. The argument applies verbatim to any promise pair (Y, N) in PromiseBQP. I recommend saying "every promise problem in PromiseBQP." This is a gap in the wording, not in the mathematics.

## 7. Path sum (§4): verified

- The prefactor is 2^{−N/2} from |+⟩ plus 2^{−NL/2} from the L Walsh kernels.
- There is no boundary linear term.
- Each x^t_i lies in exactly one cubic monomial of C(x^t). Nothing cancels it: edits have degree ≤ 2, and the temporal terms are bilinear across distinct rows. This holds for rows 1 and L too.
- The other occurrences of x^t_i are the two neighboring-row terms and at most one edit.
- `literal_path_sum` matches the formula, including the 8^{L+1} normalization.

## 8. Disposition of the changed material

| Change | Disposition |
|---|---|
| Explicit output length and precision dependence | Verified correct (§5). |
| Membership synthesis | Verified (§6). Wording note N1. |
| Computational CNOT phase | Verified: +1, wire j restored, both factor orders (§2). |
| Aaronson–Ambainis Theorem 26 and Vasconcelos normal forms | Wording is appropriately non-priority. **Factual content not verified** (no web access). See N2 and N3. |
| Ideal-padding timing | The fixed-triple text ("conversion and amplification before the reduction") is correct. The companion's "count inverses in the *entire padded word*" is correct and is required by the K = 16bM bound. |
| Zero-edit diagnostic fix | Correct. The `mask != 0 and …` guard in `phase_bit` keeps mask 0 from counting a phase on every state, which would have been a spurious −1 per row. `INVERSE` uses the edit-0 phases. Fixtures `(0,)` and `(0,0)` exercise it. |
| Broader phase/history regression checks | The fixed-triple `verify.py` has two checks independent of `phase_bit`: the recurrence check and the gate columns against hand-written expectations. The path-sum and operator checks share `phase_bit`, and the README says so. The companion's checker was **not in the packet**, so I cannot assess its new checks. |

## 9. Findings

| ID | Severity | Finding |
|---|---|---|
| — | — | **No publication-blocking proof or quantifier defect found** in Theorem 1, Lemmas 2–3, §3 constants, or §4. |
| N1 | Minor (wording) | The hardness sentence names "total BQP languages" while the theorem claims PromiseBQP-completeness (`manuscript.tex`, §1, final sentences). The argument extends verbatim. |
| N2 | Minor (citation) | The `aa` bib item says "Theorem 25" while the body also cites "Theorem 26" for programmable degree-3 layers. Montanaro Propositions 1, 7 and 8, and the Aaronson–Ambainis theorem numbers, are **not checked against primary text** in this review. The prior-work lens should confirm them. |
| N3 | Moderate (release hygiene, outside my verification) | Vasconcelos, arXiv:2609.34659 (2026), Section 9, postdates my knowledge, and I could not verify that it exists or what it says. It is also missing from the `.zenodo.json` related identifiers. Given that AI assisted the drafting, someone must confirm this citation before release. **If it cannot be confirmed, treat it as blocking.** |
| N4 | Cosmetic | The README header shows mojibake ("Ã‚Â·"). This may be a packet-transport artifact; check the frozen bytes. |
| N5 | Scope (already disclosed) | Finite checks cover one six-wire instance per gadget plus ideal-word fixtures. The compiled precision-16 words are not forward-propagated. The general case rests on the written proofs, which I re-derived independently. |
| N6 | Informational | `edit_masks` accepts parallel tuple edits, which are outside Theorem 1's model. `compile_circuit` never emits them, and the docstring says so. |

## 10. Companion context (not the target of this report)

I traced the interface only; I did not test the companion's certificate.

- **Uniform histories:** The uniform joint law holds even under cross-triple entanglement. The anticommuting X^{m_{t+1}} product has zero expectation on any state in the Z^{m_t} eigenspace, because PXP = 0.
- **Lemma 2 of the companion:** Affine parity substitution keeps everything quadratic, and the elimination identity Σ = 2(−1)^{ad+e} is correct.
- **Tensor and unital step:** The lower bound A⊗B ≥ c²I holds, and pinching and unitaries preserve ≥ cI. Cauchy–Schwarz gives the second-moment bound, with q positive on the support of c and the optimum at q ∝ |c|.
- **Finite certificate:** The table's arithmetic is self-consistent (7·4⁷ = 114,688 schedules, and the children/unresolved counts follow). The integer computation itself was **not reproduced**.
- **Dependency:** The decision corollary correctly counts M over P, P⁻¹ and V together and imports this compiler. Nothing I found in the compiler undermines that import. The standalone estimator bound does not depend on the compiler.

## 11. Residual limitations

- My verification is my own hand derivation. Nothing was executed, and no primary sources were consulted.
- The real-universality (Aharonov), amplification and Solovay–Kitaev steps are standard imports. I checked that they are used correctly, not re-proved them.
- The Lean plan is prospective only. It accurately claims no formal results, and its items 1–9 match the manuscript's actual obligations.
- Novelty is not certified. Missing search hits would not certify it either.
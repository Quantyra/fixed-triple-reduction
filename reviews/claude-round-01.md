> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

# Independent prepublication review: fixed-triple-reduction

**Lens:** proofs and quantifiers. **Reviewer:** Claude Opus 5.5, separate invocation. **Candidate:** 6005078dcaceb51fb0da21d6f8eecb568642d712, as supplied in the packet.

## Verdict: GO-WITH-NOTES

From the supplied text and code, I found no mathematical defect in Theorem 1, Lemma 2, Lemma 3 or the path-sum section. Every finding below is Minor, Editorial or Info.

The verdict only covers what I checked by hand. I did not run anything, did not check against the frozen copy and did not search the literature (see the last section).

## What I verified by hand

All of the following was checked against `manuscript.tex` and `compiler.py` as given in the packet.

**Model, sign and boundaries**
- **Amplitude is real.** H, CCZ, Z and CZ are all real gates.
- **Prefactor is 2^{-N(L+1)/2}.** One factor of 2^{-N/2} comes from preparing |+^N⟩. One comes from each of the L Walsh kernels. The final ⟨0^N| H_N contributes +2^{-N/2} and no linear phase. Coupling terms x^t·x^{t+1} appear only for t = 1..L−1.
- **The one-cubic-per-variable claim holds as a polynomial identity.** The only cubic part is Σ_t C(x^t), and those monomials are all distinct. Edit terms have degree at most 2, and the dot-product terms couple different rows, so no cubic term can cancel. This includes the rows x^1 and x^L. Each variable has at most four occurrences: its cubic, two temporal couplings and one edit.
- **Signs and margins are right.** ⟨ψ|Z_o|ψ⟩ = 1−2p. A YES instance has p ≥ 5/6, so A ≤ −2/3 + 1/16 = −29/48 ≤ −1/2, which is acceptance. A NO instance has p ≤ 1/6, so A ≥ 29/48.

**Gate identities, including global phase**
- **E and H_N E H_N.** E = B^{-1}(BE). Also (BE)B^{-1} = H_N D E D H_N = H_N E H_N, using D² = I and [D, E] = 0.
  - Code: `diagonal` = [mask, INV] and `x_diagonal` = [INV, mask], read chronologically. Both match.
- **CNOT.** Fix wire i in the Z basis with bit u and wire k in the X basis with bit v. Then C acts on the middle wire j as Z^u and T acts on j as X^v. The paper's product CTCT and the code's operator TCTC (chronological C, T, C, T) both equal (−1)^{uv}·I_j. That gives exactly H_k CZ_{ik} H_k = CNOT_{i→k}, with no stray phase, and wire j is restored.
- **Paired Hadamard.** I computed T_{xy} = ½(−1)^{(x₁+y₁)(x₂+y₂)}. Then (CTC)_{xy} = ½(−1)^{x₁y₂+x₂y₁}, and SWAP·CTC = H⊗H exactly. The code order is C, T, C, then SWAP.
- **D = H_N·B.** Code: `[0] + full_h`.
- **CCZ by shear.** With S: x₀ ← x₀+x₃, the phase of SDSD is C(x)+C(Sx) = x₃x₁x₂. Only triple 0 is affected; triple 1 does not depend on x₀.
- **Relabelling in `single_ccz`.** I traced it. Placing s₁ cannot disturb position 3, and placing s₂ cannot disturb positions 3 or 1. The reversed list of SWAPs is the exact inverse.

**Reserved wire and the echo construction**
- **Width.** 6·⌊(n+6)/6⌋ is the smallest multiple of six that is at least n+1.
- **Reserved-wire cancellation.** Pairing every logical H with H on wire n makes the circuit factor as U ⊗ H^c. The echo word then gives (U^†Z_oU) ⊗ H^{2c} = (U^†Z_oU) ⊗ I. Other padding wires are never touched.
- **Echo word.** Every compiled logical gate (X, Z, CZ, CCZ and the paired H) is an involution, so reversing the schedule produces U^†. The leading `full_h` maps |+^N⟩ to |0^N⟩. Toffoli = H_t·CCZ·H_t exactly.

**Removing the inverses (Lemma 3 and the error bound)**
- **The 2×2 rotation.** B = J^{⊗b}. On the complement of span(u, v), J equals W; that subspace is invariant and W² = I there. On the plane, Ju = −v and Jv = u − 2⟨u,v⟩v with ⟨u,v⟩ = −1/√8. In that basis the trace is 1/√2 and the determinant is 1. So cos θ = 1/(2√2) and cos 2θ = −3/4.
- **Recurrence.** a_{j+1} = −3a_j − 4a_{j−1} follows from c_{j+1} = (−3/2)c_j − c_{j−1}.
- **Test.** The integer test is exactly 2 − 2cos 2jθ ≤ 1/K², the squared chord.
- **Pigeonhole bound.** ⌈2πK⌉ ≤ 7K holds for K = 1 (⌈2π⌉ = 7) and for every K ≥ 2.
- **Error.** ‖B^{2j−1} − B^{-1}‖ = ‖B^{2j} − I‖ ≤ b/K. With K = 16bM the total error is at most 1/16 in operator norm, so the sign of the amplitude is controlled too.
- **Code.** K = `error_denominator·(width//3)·inverses`, and each inverse becomes (0, 2j−1). Both match the paper.
- **Polynomial time.** The search takes j ≤ 7K steps on O(j)-bit integers, which is poly(K). K is polynomial in the input size.

**PromiseBQP membership and completeness**
- **Hardness.** Convert the source to real gates [Aharonov], amplify, then compile. This is deterministic polynomial time.
- **Membership.** Run a Hadamard test on controlled V·H_N. Re⟨0|VH_N|0⟩ = A. Under the promise, the probability of ancilla 0 is (1+A)/2, which is at least 3/4 or at most 1/4. Unary N keeps the quantum circuit polynomial in size.

**Author-side checks, read but not run**
- In `verify.py`, the identity 2G² = tr(G)·G certifies that the largest eigenvalue of the Gram matrix is tr(G)/2. That makes `trace·d² ≤ 2·scale²` exactly the same as ‖J^{2k} − I‖ ≤ 1/d. The logic is sound, but I did not execute it.

## Findings

**F1 (Minor): the explicit length bound is never written out.**
- I counted symbols by reading `compiler.py`:
  - `full_h` has 15N symbols, half of them inverses.
  - H is 30 symbols, X/Z/CZ are 2, and CCZ is at most 30N+162.
- Apart from one 0-symbol per CCZ, M ≈ S₀/2.
- Using j ≤ 7K and K = 16bM, the forward length is at most S₀ + (2j−2)M ≤ S₀ + 224·b·M², which is roughly S₀ + 56·b·S₀².
- **Suggested fix:** state this bound in §3. It is not an error.

**F2 (Minor): the membership argument is terse.**
- One shot of the Hadamard test already succeeds with probability at least 3/4.
- The paper should say which gate set the controlled gates are built from, for example exactly in Clifford+T or by Solovay–Kitaev to 1/poly accuracy.
- It should also say how the PromiseBQP gate set is fixed when citing Aharonov.

**F3 (Editorial): product order versus chronological order.**
- The proof writes CTCT while the code applies the operator TCTC. These are equal, but the reason (Z^uX^vZ^uX^v = X^vZ^uX^vZ^u = (−1)^{uv}) should be one clause in the proof.

**F4 (Info): the path-sum check is not fully independent.**
- `literal_path_sum` and `apply_word` share the `phase_bit` function. This does not affect the proofs.

**F5 (Info): the code accepts more than Theorem 1 needs.**
- The compiler takes Z, CZ and CCZ as source gates and accepts tuple edits. `compile_circuit` itself only emits single masks of weight at most 2, as Theorem 1 requires.

**F6 (Info): literature claims not checked.**
- I did not verify that Montanaro's Propositions 1, 7 and 8 say what the paper states.
- I did not verify that Aaronson–Ambainis Theorem 25 is the right reference for the paired-Hadamard gadget.
- Consider citing Dawson et al., "Quantum computing and polynomial equations over Z₂" (2005), as prior work on path sums for H and Toffoli circuits. I am working from memory here; that citation was not checked in this run.
- Missing search hits would not certify novelty in any case.

## Companion (sampling): lens notes only, kept separate

**Checked by hand, no defect found:**
- **Uniform law under entanglement across triples.** After DE_t the state is still an eigenstate of Z^{m_{tj}}. Any nonempty product of X^{m_{t+1,j}} anticommutes with it when m_{tj}·m_{t+1,j} = 1, so every nonconstant character has expectation zero. This holds for entangled conditional states.
- **Affine parity elimination.** Solving for one bit per triple turns each cubic into a function of two bits, which has degree at most 2.
- **Quadratic Gauss-sum elimination.** I re-derived Σ_{u,v}(−1)^{uv+ua+vd} = 2(−1)^{ad}.
- **Lower-bound argument.** Unital channels preserve the strict bound ρ ≻ cI. The bound tensors as ⊗ρ_j ⪰ 32^{-b}I. Cauchy–Schwarz applies over the support of q, gives the bound 2^{b(L−10)}, and is attained by q ∝ |c_h|.
- **P^{-1} is a legal formal word.** E_tB^{-1} = B^{-1}(BE_t)B^{-1}, which adds 2 inverses per prefix layer.
- **Precision.** M is counted over the entire padded word, and the incompatible-mask example is correct.

**C1 (Major for the companion's standalone theorem, INCOMPLETE): the finite certificate is unverified.**
- The companion's `verify.py` is not in this packet. The table counts are internally consistent: 448 = 112·4, 544 = 136·4, 384 = 96·4, 256 = 64·4 and 512 = 128·4.
- I cannot confirm that the minors are positive. The standalone estimator bound is conditional on that computation.

**C2 (Minor): theorem wording does not match the proof.**
- The theorem says "padding of the compiled outputs". The proof pads the ideal formal word and then sets the precision over all of its inverses.
- Padding an already compiled word would need its own error budget, so the theorem wording should follow the proof.

**Dependency.** The companion's decision corollary uses this compiler. I found no defect in the compiler, so nothing changes there. I am not carrying uncertainty from C1 into the compiler, or confidence from the compiler into the standalone estimator bound.

## Scope and operations

- **What I did:** checked by hand the supplied manuscript, `compiler.py`, `verify.py`, README and metadata, plus the companion's LaTeX source.
- **What I did not do:**
  - I ran no tools or commands and did not execute `verify.py` or any checker. "Agree" statements in the code are the author's checks, not my results.
  - I did not compute the SHA256 hashes or compare the packet with the frozen copy or the commit.
  - I did no web or literature lookup, and no Lean, Git, file edits or messaging.
- **Plan mode:** I wrote no plan file, because this was a packet-only, no-edit invocation and the plan tools weren't available.
- **Limits:** this is not human peer review or formal certification. Ordinary BPP versus BQP remains open.
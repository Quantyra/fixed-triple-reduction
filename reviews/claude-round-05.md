> Actual provider-native AI review. Only operator workspace paths are redacted. Full original report and runtime hashes are retained. The verdict covers the stated lens and source, not missing reviewers or formal certification.

# Independent review of fixed-triple-reduction v1.0.1 (frozen candidate d846a876…), proofs and quantifiers lens

## Verdict: GO-WITH-NOTES

The mathematics of the compiler holds up, and I found no blocking defect. One minor wording correction remains in the hardness argument (F1). A one-clause fix would clear it. After that, nothing actionable from this lens stands between the candidate and GO, subject to the limits listed under "What I did not do".

## What I did and did not do

- **No tools used.** I ran no commands, read no files, did no web research and wrote no files. The original and frozen sources are untouched. All work is based on the text in this packet.
- **No execution.** I did not run `verify.py`, the compiler, or any checker. I did not recompute any SHA-256 hash. The hashes in the file headers match `evidence/reproduction-v1.0.1.json` as text, but that receipt is the author's own record, not something I checked.
- **New checks I did by hand** are listed in the next section. Everything else about execution is the author's evidence.
- **gauss.py, padding.py and verify_padding.py were not in the packet.** They belong to the sampling companion. Because I was told not to use tools, I did not open the frozen paths. So I could not check that companion's code against its text, and I give no verdict on the sampling candidate.
- **Literature not checked.** I did not confirm the cited theorem numbers (Montanaro Props 1, 7, 8; Aaronson–Ambainis Theorems 25 and 26; Aharonov; Pashayan–Wallman–Bartlett). They agree with `evidence/primary-source-checks.json`, but that is also the author's evidence. A missing search hit would not certify novelty anyway.

## What I checked by hand

1. **Formal-inverse identities.** `E = B⁻¹(BE)` and `H_N E H_N = (BE)B⁻¹` both hold because E and D are commuting diagonals and `H_N` is its own inverse. In `compiler.py`, `diagonal = [mask, INVERSE]` and `x_diagonal = [INVERSE, mask]` follow the right-to-left operator convention. In `verify.py`, `apply_word` applies the inverse row as `D·H` (unnormalized) and a forward row as `H·D·E`, which is correct.
2. **CNOT.** Take a sector with computational bit u on wire i and X-basis bit v on wire k. On the middle wire, C acts as Zᵘ and T as Xᵛ, so both CTCT and TCTC equal (−1)^{uv}. That is exactly CNOT i→k with global phase +1, and the middle wire is restored whichever wire it is, including the reserved one. Three CNOTs make SWAP.
3. **Paired Hadamard.** T has entries ½(−1)^{(x₁+y₁)(x₂+y₂)}, so CTC has entries ½(−1)^{x₁y₂+x₂y₁}. The trailing SWAP turns this into exactly H⊗H. Then `full_h` gives `H_N`, and `[0] + full_h` gives D exactly.
4. **Isolated CCZ.** The chronological word D,S,D,S gives the phase C(x)+C(Sx) = x₃x₁x₂, which uses N ≥ 6. The relabeling loop in `single_ccz` never moves a site it has already placed, and the reversed swaps undo the permutation. The CCZ is symmetric, so only the set of sites matters.
5. **Echo and reserved wire.** Every compiled gate is an exact involution with phase +1, so reversing the schedule gives U†. The reserved wire n receives an even number of Hadamards and nothing else touches it net, so the operator is (U†Z_oU) ⊗ I. With the leading `H_N` this gives ⟨0|U†Z_oU|0⟩ = 1−2p. The code's width `6*((n+6)//6)` is the smallest multiple of six that is at least n+1, as the theorem says.
6. **Inverse recurrence and error constants.**
   - Plane geometry: Ju = −v, Jv = u − 2⟨u,v⟩v with ⟨u,v⟩ = −1/√8, so determinant 1, trace 1/√2, and cos 2θ = −3/4. J is the involution W on the complement of the plane.
   - Recurrence: Chebyshev with 2cos 2θ = −3/2 gives a_{j+1} = −3a_j − 4a_{j−1}, with a₀ = 2 and a₁ = −3.
   - Test: (2·2ʲ − a_j)K² ≤ 2ʲ is exactly "squared chord ≤ 1/K²". The pigeonhole bound j ≤ ⌈2πK⌉ ≤ 7K holds because 2π < 7 and 7K is an integer.
   - Error: per-triple telescoping gives ‖B^{2j}−I‖ ≤ b/K. Since ‖B^{2j−1} − B⁻¹‖ = ‖B^{2j} − I‖, the M replacements contribute at most Mb/K = 1/16 with K = 16bM, which matches `recurrence_period(error_denominator*(width//3)*inverses)`.
   - Length: S₀ + 2jM ≤ S₀ + 224bM², and with M ≤ S₀ = O(N(s+1)) this is O(N³(s+1)²).
   - Certificate in `check_recurrence`: 2G² = tr(G)·G forces eigenvalues in {0, tr/2}, so the bound tr·den² ≤ 2·scale² is valid.
7. **README count of 7,152,220 layers (Toffoli example).** I counted the ideal word by hand: S₀ = 712 symbols, M = 354 inverses, b = 2, so K = 11328.
   - 7,152,220 = 358 + 354·20203, so it implies a period of 20204, i.e. k = 10102 ≤ 7K. An odd quotient appearing by chance is unlikely, so this independently supports my count.
   - A by-hand floating-point check gives 10102·arccos(−3/4) ≈ 3889·2π − 4.45×10⁻⁵. That is within the chord tolerance 1/K ≈ 8.8×10⁻⁵, so k = 10102 is a valid return time. I did not check that it is the smallest one.
8. **Path sum.** The prefactor is 2^{−N(L+1)/2}: one factor from |+⟩ and one from each of the L Walsh kernels. The final ⟨0| adds no phase. The cubic part is exactly Σ_t C(xᵗ), because edits and time-adjacency terms have degree at most 2. So every variable xᵗᵢ, including rows 1 and L, is in exactly one cubic. `literal_path_sum` uses the matching 8^{−(L+1)} for N = 6, and its phase evaluator is separate from the bit-mask one.
9. **PromiseBQP membership.** P(ancilla = 1) = (1−A)/2, so the ideal test gives ≥ 3/4 or ≤ 1/4. Total synthesis error 1/32 moves the probabilities to 11/16 and 5/16, which already meet the 2/3 / 1/3 thresholds. Synthesizing each controlled gate as a whole means any per-gate phase is global to the whole test.
10. **Hardness.** With the source amplified to p ≤ 1/6 or p ≥ 5/6, the target magnitude is at least 2/3 − 1/16 = 29/48 > 1/2, and the sign convention is consistent. The reduction is deterministic, polynomial-time, many-one, and covers all of PromiseBQP. The text does not claim the target problem is total.

## Findings

**F1 (Minor, recommended correction): the error condition in the hardness argument is too weak as written.** The Theorem 1 discussion says: "choose the initial approximation error smaller than the source promise gap before amplification."
- With the usual meaning of gap (a − b = 1/3), this does not keep the cases apart. Acceptance probabilities a − ε and b + ε separate only if ε < (a − b)/2.
- If ε means operator-norm error, the probability error can be up to 2ε, which tightens the condition further.
- The proof is easy to repair, since ε can be made inverse-polynomially small. But a sufficient condition stated in the proof is wrong as quantified.
- **Suggested fix:** "approximate so that acceptance probabilities change by less than half the promise gap (e.g. operator-norm error ≤ 1/24 for thresholds 2/3, 1/3)."

**Informational, no change needed:**
- (a) Solovay–Kitaev synthesis is only accurate up to a global phase per gate. This is harmless here because whole controlled gates are synthesized. Adding "up to global phase" would be optional.
- (b) For the precision-16 fixtures, the check that compiled runs equal `positive_runs` on the same ideal word mostly confirms the code agrees with itself. Only the Toffoli fixture independently tests the logical translation. The README already says that forward words are not propagated, so this is disclosed scope, not a defect.

## Scope assumptions (these are limits, not defects)

- The source model is real H/Toffoli/X. Universality relies on Aharonov plus Solovay–Kitaev, and amplification is done in the source model.
- Width and layers are given explicitly. The bound is polynomial in the precision denominator's value, not its bit length.
- The finite checks cover width six. The general bounds rest on the written proofs.
- There is no Lean or human certification, and none is claimed.
- The prior-art comparison is not a novelty certificate.
- BPP versus BQP remains open.

## Companion (sampling) paper: context only, no verdict

From the text alone, these steps check out:
- **Equal probabilities for every history:** the anticommutation argument works for entangled states and cross-triple edits.
- **Parity elimination:** solving each parity for one bit keeps every term at degree ≤ 2 and leaves 2bL free variables.
- **Gauss-sum step:** summing a pair gives 2(−1)^{ad+e}. The constant, zero-linear-part and unused-variable cases give an integer times a power of 1/√2.
- **Certificate and lower bound:** the dephasing/K_e map and the ⪰ I/32 bound are preserved under tensoring. The table arithmetic is internally consistent, but I did not recompute the certificate values. Cauchy–Schwarz, with q supported wherever c_h ≠ 0, gives 2^{b(L−10)}.
- **Padding:** P, P⁻¹, V adds 30 symbols and 15 inverses, and all M = M₀ + 15 inverses count toward one precision K = 16bM.

I could not check `quadratic_sum`, `history_coefficient` or how the padding inverses pass through the code, because that source was not supplied. The application to arbitrary amplified decisions imports this compiler; I found no blocking defect here, and F1 affects only one sentence of this paper's hardness argument.

## Answer to Dan

Not yet as it stands. The paper needs the one-clause fix in F1 first. After that I see no remaining actionable finding from this lens, but a fresh check of the revised text would still be needed.
# Provider-native three-lens review

This release is an informal mathematical preprint. Agent review is not independent human peer review, Lean certification, or novelty certification. Separate native Claude Opus, AGY Gemini 4 Hydrogen High and Grok 4.7 invocations review each manuscript. Claude checks proofs and quantifiers; AGY checks resources and reproducibility with an actual assertion-enabled Python rerun; Grok challenges scope and primary prior-work comparisons. Configured AGY/Grok model labels are recorded as such; they are not an independent server attestation. Frozen inputs, reports, prompt hashes and final-source hashes are retained by the release operator.

## Initial findings and revisions

The original frozen candidate is `6005078dcaceb51fb0da21d6f8eecb568642d712`.

Claude and AGY returned GO-WITH-NOTES. Clarifications make the explicit polynomial length and precision parameter dependence visible, spell out controlled-gate synthesis for membership, and credit earlier Hadamard--Toffoli path sums. The README distinguishes ideal/run checks from full forward propagation and states the shared phase helper limitation. The large constants (a six-wire single-Toffoli example expands to 7,152,220 layers at the fixed precision) are implementation cost, not a smaller asymptotic claim. Finite tests support the construction but do not establish all widths or asymptotic bounds; those use the written proofs.

## Final release gate

Final exact-source review and separate publication decision are recorded in the release evidence. A pending or failed review is not a release clearance. Ordinary BPP versus BQP remains open. The sampling certificate and raw estimator bound stand independently; its application to arbitrary quantum decisions imports the fixed-triple compiler. No general classical lower bound, optimal estimator across representations, or fixed-confidence sample complexity bound is claimed.

Grok’s initial scope/prior-work review returned GO-WITH-NOTES. The computational CNOT identity and its restored auxiliary wire are now explicit, and the comparison includes Aaronson--Ambainis Theorem 26 as well as Theorem 25. A closer general cubic-layer form is acknowledged without asserting priority for the mandatory-cover form. Searched neighboring constructions and missing hits do not certify novelty.

## Exact final-source review coverage and dispositions

See [review-evidence.json](review-evidence.json) for the frozen source hashes, actual native invocations, original/public report hashes and exact coverage of the final sources. All baseline files were verified against committed Git blobs. Reports are path-redacted public copies; complete raw originals and invocation logs are retained by the operator. These audit records are added after review, without changing any mathematical source, checker/compiler, PDF or assurance plan.

| Lens | Final coverage | Outcome |
| --- | --- | --- |
| Claude Opus (native usage: claude-opus-5-5), proofs/quantifiers | [Full revised-source review](reviews/claude-round-02.md) and [final wrapper delta](reviews/claude-round-04.md) | GO-WITH-NOTES; no blocking mathematical finding after dispositions |
| AGY Gemini 4 Hydrogen High (configured), resources/reproducibility | [Full revised-source review](reviews/agy-round-02.md) and [final delta/checker rerun](reviews/agy-round-04.md) | GO-WITH-NOTES; no blocking finding after dispositions |
| Grok 4.7 (configured), scope/prior work | [Full final snapshot](reviews/grok-round-03.md) | GO-WITH-NOTES; no blocking finding after dispositions |

The README encoding and citation-schema issues are corrected. Root validated the actual final CFF against the official 1.2.0 schema and bound all source hashes to committed blobs. Claude’s recent-citation existence condition is resolved by actual primary-page verification and Grok’s source comparison; the Vasconcelos and Aaronson--Ambainis forms are explicitly distinguished without a priority claim. The body names both Aaronson--Ambainis Theorems 25 and 26; the bibliography points to the same paper. UTC/Hawaii dates are consistent.

Nonblocking limitations remain visible: finite diagnostics do not kernel-certify the asymptotic statements; source universality/amplification/synthesis imports are standard mathematical dependencies; large explicit layer counts limit practicality; full-manuscript formal assurance is prospective; literature search does not establish priority. Wording about total BQP languages is an additional total-language consequence of a reduction already defined for promised sources, not a restriction of the PromiseBQP-completeness claim.

The sampling raw certificate and estimator theorem are independent of the compiler. Only its application to arbitrary quantum decisions imports the compiler, and pads the ideal word before one global compilation. Ordinary BPP versus BQP remains open.

Final Grok’s paired-Hadamard attribution note is nonblocking: the shared two-qubit phase identity underlies the Aaronson--Ambainis gadget, while this compiler explicitly restores the swap rather than tracking it by relabeling. This is an adaptation of that identity, not a claim that the two full words are identical. Root and AGY’s committed-byte checks close Claude’s hash-binding and companion-glyph conditions. Both final PDFs rebuild byte-identically and all pages were visually checked. The controlled-gate approximation is used only to retain a constant membership gap; no sharper numerical acceptance probability from a review report is needed or claimed.

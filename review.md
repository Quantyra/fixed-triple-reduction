# Provider-native three-lens review

This release is an informal mathematical preprint. Agent review is not independent human peer review, Lean certification, or novelty certification. Separate native Claude Opus, AGY Gemini 4 Hydrogen High and Grok 4.7 invocations review each manuscript. Claude checks proofs and quantifiers; AGY checks resources and reproducibility with an actual assertion-enabled Python rerun; Grok challenges scope and primary prior-work comparisons. Configured AGY/Grok model labels are recorded as such; they are not an independent server attestation. Frozen inputs, reports, prompt hashes and final-source hashes are retained by the release operator.

## Initial findings and revisions

The original frozen candidate is `6005078dcaceb51fb0da21d6f8eecb568642d712`.

Claude and AGY returned GO-WITH-NOTES. Clarifications make the explicit polynomial length and precision parameter dependence visible, spell out controlled-gate synthesis for membership, and credit earlier Hadamard--Toffoli path sums. The README distinguishes ideal/run checks from full forward propagation and states the shared phase helper limitation. The large constants (a six-wire single-Toffoli example expands to 7,152,220 layers at the fixed precision) are implementation cost, not a smaller asymptotic claim. Finite tests support the construction but do not establish all widths or asymptotic bounds; those use the written proofs.

## Final release gate

Final exact-source review and separate publication decision are recorded in the release evidence. A pending or failed review is not a release clearance. Ordinary BPP versus BQP remains open. The sampling certificate and raw estimator bound stand independently; its application to arbitrary quantum decisions imports the fixed-triple compiler. No general classical lower bound, optimal estimator across representations, or fixed-confidence sample complexity bound is claimed.

Grok’s initial scope/prior-work review returned GO-WITH-NOTES. The computational CNOT identity and its restored auxiliary wire are now explicit, and the comparison includes Aaronson--Ambainis Theorem 26 as well as Theorem 25. A closer general cubic-layer form is acknowledged without asserting priority for the mandatory-cover form. Searched neighboring constructions and missing hits do not certify novelty.

# Prospective full-manuscript formal assurance plan

Status: C1 intake only; no Lean source, theorem acceptance, kernel check, execution lease or certification is claimed by this release. Python checks are finite diagnostics. The entire manuscript is the assurance scope, including bridge lemmas and complexity/normalization claims, rather than only a small auxiliary identity. PaperMill may coordinate a future scoped certification campaign; this document starts no job.

Allowed foundations must be recorded before work (normally Lean/mathlib with standard propext, Quot.sound and Classical.choice where needed). No `sorry`, unreviewed axioms, strengthened assumptions or weakened target may close a claim. Fix Lean/mathlib versions and source hashes, admit a non-retired compiler host with an exclusive lease, preserve other jobs, record build output and `#print axioms` for every exported result, and obtain the required exact-source three-lens review. CPU-06/webserver is excluded. Generated candidate proofs alone do not establish acceptance.

1. Define the explicit real-circuit input model, unary/explicit width, gate words, signed amplitude and target promise.
2. Prove the exact B, E, conjugation, CNOT/SWAP and spare-wire Hadamard identities including global phase and all wire permutations.
3. Derive isolated CCZ from the fixed cubic cover, source echo and both boundary states.
4. Bound ideal length and formal inverse count from the original gate count and width.
5. Prove the two-dimensional rotation decomposition and exact integer recurrence, finite return-time existence j <= 7K, chord comparison and integer bit bounds.
6. Prove tensor/product telescoping and the global 1/16 signed-amplitude error, with explicit positive-word length O(N^3(s+1)^2) and uniform polynomial construction.
7. Prove the full Boolean path-sum formula, normalization, one-cubic occurrence per free variable and the boundary rows.
8. Formalize the reduction's completeness/membership and all real-universality, amplification and gate-synthesis imports explicitly. Any imported standard theorem not formalized must be listed as a remaining assurance obligation, not silently treated as kernel checked.
9. Relate executable compiler encodings and run expansion to mathematical words; prove all API preconditions and separate finite regression coverage from the asymptotic theorem.

Acceptance requires a theorem-to-manuscript coverage table with every item discharged or explicitly outstanding, including external imports and computational/resource claims. Ordinary BPP versus BQP remains open.

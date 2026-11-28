> Provider-native AI review. Workspace paths are redacted; scientific text and verdict are preserved. Original-byte hash and runtime identity are recorded in review-evidence.json. Reviewer findings require disposition and are not additional manuscript claims.

# Delta re-review: fixed-triple-reduction

**Candidate:** `a5ffb09c3908ba326f7af93f7dc22a36d98bd586`
**Lens:** Proofs and quantifiers, plus resource and reproducibility. Claude Opus 5.5, fresh invocation, with my prior report as context.
**Verdict:** **GO-WITH-NOTES.** Both wrapper corrections are right as supplied. The claimed hash delta matches the claimed change set. None of the remaining findings blocks release.

---

## 0. What I did and didn't do

- **What I did:** I read the supplied packet text and checked it by hand, including hand arithmetic for the ORCID checksum and the epoch date.
- **What I did not do:** I made no tool calls. I did not read files from disk, hash any bytes, run the schema validator, browse, make edits, or run Git, Lean or Lake. Plan mode was active, but you said no tools, so there is no plan file and the report is inline.
- **Whose evidence is whose:** The CFF 1.2 schema pass and the four primary-citation retrievals are **Root's** results. The Vasconcelos confirmation is Root's and the initial Grok reviewer's. I did not reproduce any of them.
- **Hashes:** My prior review was also packet-only. It checked the text of the files, not their bytes, so I never computed any of these SHA-256 values. The link between "the file I reviewed" and "this hash" is Root's claim, not something I established.
- **Scope:** Ordinary BPP versus BQP remains open. The sampling raw certificate and its bound stand on their own; the arbitrary-decision application imports the fixed-triple compiler. There is no human peer review, Lean certification or novelty attestation.

## 1. Hash coverage

- **Count:** 12 files are listed. Ten are unchanged (old hash equals new hash) and two changed: `CITATION.cff` and `README.md`. That is exactly the delta you describe.
- **Unchanged files:** `manuscript.tex`, `manuscript.pdf`, `compiler.py`, `verify.py`, `review.md`, `lean-certification-plan.md`, `.zenodo.json`, `LICENSE`, `.gitattributes` and `.gitignore` all keep their prior hashes. So no theorem, code, PDF, DOI or scope change can have entered through the fixed-triple tree, provided the hashes are faithful.
- **Companion README not covered:** You say *both* READMEs changed, but the companion README's hashes and text are not in this packet. I cannot check that part of the delta. This verdict covers fixed-triple only.
- **R1 (reproducibility):** The environment reports that this directory is not a Git repository. That means I cannot connect the 40-hex candidate ID to these file hashes.
  - Root should confirm the hashes were taken from the committed blobs or the release archive, not from a Windows working tree.
  - If `.gitattributes` normalizes line endings, CRLF and LF checkouts of `README.md` and `CITATION.cff` produce different SHA-256 values.

## 2. CITATION.cff correction: verified as supplied

- **The `type` fix:** In CFF 1.2.0, top-level `type` only accepts `software` or `dataset`, and defaults to `software`. `type: article` was invalid, so removing it is the right minimal fix. This agrees with Root's schema pass.
- **Required fields:** `cff-version`, `message`, `title` and `authors` are all present.
- **Field checks:**
  - **`orcid`:** It matches the schema pattern. I checked the ISO 7064 mod 11-2 check digit for 0009-0002-9123-7435 by hand: it is **5**, which is correct. That shows the iD is well formed, not who owns it.
  - **`license: CC-BY-4.0`:** Valid SPDX identifier.
  - **`doi`:** `10.5281/zenodo.24623150` matches the DOI pattern.
  - **`date-released`:** Quoted ISO date, accepted.
- **Consistency with other files:** Title, version 1.0.0, DOI, ORCID, affiliation and the date 2026-11-27 all agree with `.zenodo.json` and the README. `SOURCE_DATE_EPOCH=1795737600` works out to exactly 2026-11-27T00:00:00Z (20,784 days).
- **R2 (minor, metadata):** With no `type`, the file now declares itself software, while the `message` says "cite the preprint."
  - The CFF 1.2 way to express that is a `preferred-citation:` block with `type: article`. I recommend it, but it is not required for validity. Adding it would be another wrapper change and would need its own schema run and delta check.
  - Zenodo's GitHub integration gives `.zenodo.json` (`upload_type: publication`, `publication_type: preprint`) precedence over the CFF file, so the archived record type is not affected.

## 3. README.md glyph correction: verified as far as the text shows

- **Middle dots:** The two U+00B7 middle dots (one in the header, one in the citation-links line) now display correctly, and the mojibake from my prior N4 ("Ã‚Â·") is gone. The supplied text is consistent with valid UTF-8 (C2 B7). Only a byte-level check proves the encoding, since transport can re-encode text. I did not do one.
- **Minus sign:** I see no minus-sign character anywhere in the supplied fixed-triple README. That repair is probably in the companion README, which is not in this packet.
- **Nothing else changed:** All other claims match what I reviewed before: 192 columns, 7 path sums, 8 return-time bounds, 5 source examples, 1 expanded word, O(N³(s+1)²), the precision-value disclosure, and the 7,152,220-layer figure I hand-checked last time. The example also still works: input 3 = 011 with the low bit numbered zero, and Toffoli sets bit 2.
- **R3 (cosmetic):** "circuit--cubic" is a LaTeX habit. GitHub Markdown shows it as a literal "--".

## 4. My prior findings, given the delta

| ID | Status |
|---|---|
| N1, "total BQP languages" vs PromiseBQP | **Still open.** `manuscript.tex` is unchanged. It is wording only, and the argument extends verbatim. Not blocking. |
| N2, Aaronson–Ambainis theorem numbers | **Largely resolved, by Root's evidence, not mine.** Root's retrieval says Theorem 25 has one programmable monomial per layer, which matches the README sentence and the bib note. Theorem 26 allows general degree-3 programmable layers, which matches the body's citation. Montanaro Propositions 1, 7 and 8 and Aharonov quant-ph/0301040 are **not** in Root's confirmation list, so they remain unchecked against primary text by anyone in this packet. |
| N3, Vasconcelos arXiv:2609.34659 | **The blocker condition is cleared, based on Root's and Grok's confirmation.** I have not checked it myself; the paper is after my knowledge cutoff. The ID format and the "submitted 28 September 2026" date are consistent with the 2609 prefix. Residual: `.zenodo.json` still has no `references` entry for `10.48550/arXiv.2609.34659`. That is a metadata gap, not a blocker. |
| N4, README mojibake | **Resolved** for the fixed-triple README (§3). |
| N5, N6 | Unchanged and already disclosed. |

## 5. Other residual notes

- **R4 (provenance, informational):** Root's retrievals are timestamped 2026-11-28 08:49 UTC, but this session's date is 2026-11-27. That only fits if local time is UTC−9 or further west, or if the session date is stale. Root should check the clock or timezone before quoting these timestamps as retrieval evidence.
- **R5 (informational):** `review.md` is unchanged, so it does not record this wrapper delta or its re-review. The `.zenodo.json` description says the reviews and their dispositions accompany the archive. Either note the delta review elsewhere in the archive, or accept that `review.md` covers only up to the full review.
- **Still prospective:** The GitHub `tree/v1.0.0` URL and the reserved DOIs are not evidence of publication until they resolve.

## 6. Verdict

**GO-WITH-NOTES.**

- The CFF `type` removal is correct and minimal.
- The README middle dots are repaired, as far as the supplied text shows.
- The hash delta is exactly {CITATION.cff, README.md}, as claimed.
- The math, code and PDF are unchanged from my prior GO-WITH-NOTES review.
- The two remaining preconditions are Root's:
  - confirm the companion README delta, which is not in this packet;
  - confirm the hashes come from committed or archive bytes (R1).
---
name: submission-audit
description: Run the complete pre-submission audit of a manuscript package — every float cited and searchable, DOI list verified, numbers consistent across abstract/body/tables/letter, declarations present, suggested reviewers independent. Use as the final gate before uploading a submission or resubmission, when a journal's technical check bounced the paper, or when assembling the submission package files.
---

# Submission Package Audit

## Why this exists

A paper passed everything its authors checked — and was still bounced by the publisher's technical check, because the body text said `(Ta-ble 2)` where a script searched for `Table 2`. The same manuscript contained two floats with no in-text callout at all, unnoticed. Technical-check rejections and integrity flags cost weeks; every one of them is mechanically detectable in advance.

This skill is the **final gate** — run it on the compiled artifacts, not the source. It composes the other skills in this pack into one ordered checklist.

## The audit (in order)

1. **Float searchability** (`float-check`) — every Table/Figure/Algorithm: caption present, body callout present, label searchable as a contiguous string in the PDF text layer, numbering gap-free. Compile the final PDF first; a stale PDF invalidates the audit.
2. **DOI verification** (`doi-verify`) — every reference resolves in Crossref, titles match, and the control-DOI self-check passed. Fabricated DOIs are integrity violations; fix, don't argue.
3. **Citation accuracy** (`citation-accuracy`) — every claim-citation pair traces to source text. Pay special attention to references added late or by AI tools.
4. **Bibliography fields** (`bib-fields`) — journal names, publication years, volumes against authoritative sources; unresolved conflicts flagged, not guessed.
5. **Number consistency** (`number-integrity`) — headline numbers identical across abstract / body / tables / figures / cover letter / highlights; no count wearing a percent sign; no statistic back-derived from a mean.
6. **Citation ordering** (`ref-ordering`) — keys renumbered by script, zero undefined keys, float numbering matches first-mention order.
7. **Claims language** (`claim-attribution`) — no causal connectives on multi-factor comparisons.
8. **Package completeness** — all declaration items the venue requires are present: data availability (state the real policy — never promise a public link that does not exist), code availability, conflict-of-interest, funding, AI-usage disclosure if the venue asks, ethics statement where applicable.
9. **Suggested reviewers, if requested** — no recent co-authors, no same-institution colleagues, no collaborators from the last ~3 years; each suggestion justified in one sentence. Editors check, and violations read as gamesmanship.

## Report format

A single gate table: audit item | result (PASS / FAIL / N-A) | blocker count. The package is ready only when every blocker is fixed and the **final, recompiled PDF** passes items 1–5 again — fixes invalidate earlier audits.

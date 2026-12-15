---
name: submission-audit
description: Run the complete pre-submission audit of a manuscript package — every float cited and searchable, DOI list verified, numbers consistent across abstract/body/tables/letter, declarations present, suggested reviewers independent. Use as the final gate before uploading a submission or resubmission, when a journal's technical check bounced the paper, or when assembling the submission package files.
---

# Submission Package Audit

## Why this exists

A paper passed everything its authors checked — and was still bounced by the publisher's technical check, because the body text said `(Ta-ble 2)` where a script searched for `Table 2`. The same manuscript contained two floats with no in-text callout at all, unnoticed. Technical-check rejections and integrity flags cost weeks; every one of them is mechanically detectable in advance.

This skill is the **final gate** — run it on the compiled artifacts, not only the source. It composes the other skills in this pack into a two-phase checklist so mechanical gates complete reliably before heavy semantic review begins.

## Phase 1: Mechanical gates (run scripts first, save JSON/logs)

1. **Float searchability** (`float-check`) — run `pcheck floatcheck manuscript.pdf` on the **freshly compiled** PDF. Every Table/Figure/Algorithm has a caption, a body callout, an intact single-line searchable callout, and gap-free numbering. A stale PDF invalidates the audit.
2. **DOI verification** (`doi-verify`) — run `pcheck refcheck -f references.bib --strict --json` (includes control-DOI self-check, Crossref + `doiRA`/DataCite fallback, title matching, and `NO_DOI` flagging). Fabricated DOIs are integrity violations; fix, don't argue.
3. **Citation & float ordering** (`ref-ordering`) — run `python scripts/renumber_refs.py main.tex --bib references.bib`. Zero undefined keys, zero stray literal numeric citations (`[12]`), and no same-kind float placement vs first-mention conflicts.

Fix mechanical blockers (or record them clearly) before spending context on Phase 2.

## Phase 2: Semantic & package checks (batch large reference lists)

4. **Citation accuracy** (`citation-accuracy`) — check claim-citation pairs against source text (local PDFs first, then open APIs). For manuscripts with >20 references, audit in batches (prioritizing quantitative claims and recently/AI-added citations) rather than skimming all at once. Mark inaccessible papers `UNVERIFIED` instead of guessing.
5. **Bibliography fields** (`bib-fields`) — compare journal names, publication years, volumes/issues, and pages against authoritative sources (starting from Phase 1 JSON metadata); mark unresolved conflicts `UNRESOLVED`, never guess.
6. **Number consistency** (`number-integrity`) — headline numbers identical across abstract / body / tables / figures (plus cover letter and highlights if present in the package); no count wearing a percent sign; no statistic wrongly back-derived from a summary.
7. **Claims language** (`claim-attribution`) — no unqualified causal connectives on multi-factor comparisons in Abstract/Results/Conclusions; Discussion hypotheses explicitly hedged.
8. **Package completeness** — verify required declarations are present: data availability (state the real policy — never promise a public link that does not exist), code availability, conflict-of-interest, funding, AI-usage disclosure if requested, and ethics statement where applicable. Mark items not applicable to the venue `N/A`.
9. **Suggested reviewers, if requested** — confirm whether the venue asks for them (`N/A` if not). Check for recent co-authors, same-institution colleagues, or recent collaborators (~3 years), and justify each suggestion in one sentence. If network/publication lookup is unavailable to verify co-authorship, mark `UNVERIFIED` for the author to confirm.

## Report format

A single gate table: audit item | result (`PASS` / `FAIL` / `UNVERIFIED` / `N/A`) | blocker count | evidence/notes. The package is ready only when every `FAIL` blocker is fixed, every load-bearing `UNVERIFIED` item is resolved by the author, and the **final recompiled PDF** passes Phase 1 and item 6 again — edits invalidate earlier audits.

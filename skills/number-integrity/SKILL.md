---
name: number-integrity
description: Verify numeric consistency after batch edits — counts mislabeled as percentages, statistics back-derived from summaries, and stale numbers left from earlier drafts. Use after any bulk find-replace of numbers, after revising results or abstracts, and once before every submission.
---

# Number Integrity After Batch Edits

## Why this exists

A bulk find-replace that wrapped every number in one template converted a pure count — "229 of 1,025 patients" — into "229% of 1,025 patients". The LaTeX source shows `229\%` vs `229$` almost identically; **the typo is invisible in source and only surfaces when the PDF text is extracted and every number is re-checked**. Batch edits to numbers demand a separate verification pass, not a visual review.

## Procedure

1. **After any bulk numeric replacement**, extract the compiled PDF text (`pypdf` / `pdftotext`) and locate every edited number in its final rendered form.
2. **Counts and percentages get different templates — always.** Verify no count, sample size, or score was caught by a percentage template: search for `%` near digits and cross-check each against its denominator or unit context (flag obvious impossibilities like `>100%` on proportions or `%` on raw counts).
3. **Recompute from raw records, never back-derive from averages.** Algebraic shortcuts that only hold under hidden edge-case assumptions break silently (for example, inferring a binary set-size proportion from an average set size fails whenever empty sets exist). When a reported summary statistic depends on per-item records or multiple runs, recompute it directly from the source table/logs and state the exact aggregation axis and summary method.
4. **Check whether an average hides subgroup or run-level failures.** A clean mean can mask severe under-performance on individual seeds, cohorts, or stress regimes. When reporting averages over repeated runs or heterogeneous subgroups, verify the spread or worst-case range (e.g. SD, IQR, CI, or min/max) and report it whenever individual failures would change the conclusion.
5. **Single-version sweep.** When results arrive in stages, earlier drafts accumulate stale numbers. Before submission, list every headline number across abstract, body, tables, figures, cover letter, and highlights (whichever exist) — then verify **all copies of each number agree** with the final run. A stale "86.2%" in the abstract while the body says "87.5%" is a classic review trigger.
6. **Pre-defined pass/fail criteria stay frozen.** If an acceptance threshold or evaluation rule was defined before the final run, report PASS and FAIL exactly as observed — do not redefine the criterion post hoc or treat an error in the opposite direction as a "fix".

## Report format

Per edited number: location (file/page), old value, new value, verified-rendered value, and a PASS/FAIL for unit/percent integrity. Close with a cross-document consistency table for headline numbers.

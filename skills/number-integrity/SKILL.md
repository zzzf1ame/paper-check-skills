---
name: number-integrity
description: Verify numeric consistency after batch edits — counts mislabeled as percentages, statistics recomputed from means, and stale numbers left from earlier drafts. Use after any bulk find-replace of numbers, after revising results or abstracts, and once before every submission.
---

# Number Integrity After Batch Edits

## Why this exists

A bulk find-replace that wrapped every number in one template converted a pure count — "229 of 1,025 patients" — into "229% of 1,025 patients". The LaTeX source shows `229\%` vs `229$` almost identically; **the typo is invisible in source and only surfaces when the PDF text is extracted and every number is re-checked**. Batch edits to numbers demand a separate verification pass, not a visual review.

## Procedure

1. **After any bulk numeric replacement**, extract the PDF text (pypdf / `pdftotext`) and locate every edited number in its final rendered form.
2. **Counts and percentages get different templates — always.** Verify no count was caught by a percentage template: grep the source for stray percent signs near digits and cross-check each `%` against the denominator context.
3. **Recompute, never back-derive.** A statistics must be computed from raw counts — the rule "full-set proportion = mean set size − 1" holds only when no empty sets exist. If a reported statistic was derived from an average instead of direct counts, recompute it from the per-item records and state the aggregation (model / stress / level / calibrator, cross-seed summary method).
4. **Min/max alongside the mean.** A good average can hide individual seeds that badly under-cover. When a metric is reported as an average over runs, report min and max in the same sentence or table cell.
5. **Single-version sweep.** When data arrives in stages, earlier drafts accumulate stale numbers. Before submission, list every number that appears in abstract, body, tables, figures, cover letter, and highlights — then verify **all copies of each number agree** with the final run. A stale "86.2%" in the abstract while the body says "87.5%" is a classic desk-reject review trigger.
6. **Frozen rules, honest verdicts.** If a pass/fail rule was fixed before the final run, report PASS and FAIL exactly as observed. Over-coverage is not a "fix" of under-coverage.

## Report format

Per edited number: location (file/page), old value, new value, verified-rendered value, and a PASS/FAIL for count-vs-percent classification. Close with the cross-document consistency table for headline numbers.

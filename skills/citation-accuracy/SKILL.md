---
name: citation-accuracy
description: Check that every number, claim, and factual statement attached to a citation is actually supported by the cited source. Use when a review, related-work section, or clinical/empirical claims section has been drafted or edited, when citations were added by an AI tool, or before any submission of a manuscript heavy on referenced claims.
---

# Citation Accuracy (Anti-Overcitation)

## Why this exists

A submitted review attached four specific claims to one source — post-treatment antibody-titer changes, survival figures for a specific antibody, a diagnostic-antibody combination, and a second-line drug list. **None of the four appeared anywhere in that source's abstract.** Each DOI was real; the citations were still fabrications. Overcitation is soft fabrication and is treated the same way by editors.

The rule this skill enforces: **a DOI being real does not make a citation valid.** Every number or conclusion must trace to an actual sentence in the cited source.

## Procedure

1. **Inventory every claim-citation pair.** Scan the manuscript for sentences containing a number, a comparison, a temporal claim, or a list — followed by `[n]` / `\cite{...}`. Each is a claim-citation pair.
2. **For each pair, pull the source's own words**: the abstract at minimum; the full text for load-bearing claims. Match key phrases by literal string search, not by memory.
3. **Classify**:
   - **Supported** — the claim's substance appears in the source (numbers, conclusions, named items).
   - **Overreach** — the source says something *nearby* but weaker, stronger, or about a different population/metric. Rewrite the claim to exactly what the source says.
   - **Fabricated** — nothing like it exists in the source. Delete the claim, or rewrite it as a general synthesis statement **with no citation** ("second-line options remain debated"), never re-hang it on the same source.
4. **Watch the two classic sneaks**:
   - *Field-consensus smuggling*: a widely known fact hung on one paper that never states it. Widely-known does not need a citation; it does not need *that* citation.
   - *Experience-to-evidence translation*: a supervisor's or client's anecdotal statement ("this operation is rarely done") must NOT become a factual claim like "the literature reports limited cases [15]" — that converts opinion into a false empirical statement. Normative phrasings ("should be applied cautiously", "not recommended as first-line") are the honest alternative.
5. **Report** each unsupported pair with the source's abstract quote next to the manuscript sentence, so the fix is a comparison, not a judgment call.

## Report format

A table: manuscript sentence | cited source | verdict (supported / overreach / fabricated) | source quote | suggested fix. Fabricated claims are submission blockers.

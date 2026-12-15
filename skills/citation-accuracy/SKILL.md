---
name: citation-accuracy
description: Check that every number, claim, and factual statement attached to a citation is actually supported by the cited source. Use when a review, related-work section, or clinical/empirical claims section has been drafted or edited, when citations were added by an AI tool, or before any submission of a manuscript heavy on referenced claims.
---

# Citation Accuracy (Anti-Overcitation)

## Why this exists

A submitted review attached four specific claims to one source — post-treatment antibody-titer changes, survival figures for a specific antibody, a diagnostic-antibody combination, and a second-line drug list. **None of the four appeared anywhere in that source's abstract.** Each DOI was real; the citations were still fabrications. Overcitation is soft fabrication and is treated the same way by editors.

The rule this skill enforces: **a DOI being real does not make a citation valid.** Every number or conclusion must trace to an actual sentence in the cited source.

## Procedure

1. **Inventory every claim-citation pair.** Scan the manuscript for sentences containing a number, a comparison, a temporal claim, or a list — followed by `[n]` / `\cite{...}`. Prioritize load-bearing quantitative claims and citations added late or by AI tools.
2. **Retrieve the source's own words** in this order (do not rely on memory):
   - local PDFs / author-supplied reference folder first (for full text, especially load-bearing quantitative claims)
   - open bibliographic/full-text APIs: PubMed / Europe PMC, OpenAlex, Semantic Scholar, arXiv, Crossref abstract metadata, or the publisher landing page
   Match key phrases and numbers by literal search inside the retrieved text.
3. **Classify every checked pair into one of four verdicts**:
   - **Supported** — the claim's substance appears in the source (numbers, conclusions, named items).
   - **Overreach** — the source says something *nearby* but weaker, stronger, or about a different population/metric. Rewrite the claim to match what the source actually says.
   - **Fabricated** — the retrieved full text (or abstract, when the claim clearly contradicts or is absent from the paper's actual topic) does not contain anything supporting it. Delete the claim, replace with the real source, or rewrite as an uncited synthesis statement ("second-line options remain debated") — never re-hang it on the same source.
   - **Unverified** — the paper is paywalled or only a brief abstract is reachable while the claim concerns a detail that could plausibly live in the full text. **Never guess and never mark an inaccessible paper as Fabricated**; flag it explicitly so the author can verify against their own PDF.
4. **Watch the two classic sneaks**:
   - *Field-consensus smuggling*: a widely known fact hung on one paper that never states it. Widely known does not need a citation; it certainly does not need *that* citation.
   - *Experience-to-evidence translation*: an anecdotal statement ("this operation is rarely done") must NOT become a factual claim like "the literature reports limited cases [15]" — that converts opinion into a false empirical statement. Normative phrasings ("should be applied cautiously", "not recommended as first-line") are the honest alternative.
5. **Report** each non-Supported pair with the source quote (or access gap for `Unverified`) next to the manuscript sentence, so the fix is a comparison, not a judgment call.

## Report format

A table: manuscript sentence | cited source | verdict (`supported` / `overreach` / `fabricated` / `unverified`) | source quote or access note | suggested fix. Fabricated claims are submission blockers; unverified load-bearing claims require author confirmation against full text before submission.

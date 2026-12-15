---
name: float-check
description: Verify that every Table and Figure in a compiled manuscript PDF has a caption, is cited in the body text, and is findable by a plain-text search for its label. Use after compiling a manuscript PDF, before any journal submission or resubmission, or when a publisher's technical check bounced the paper for undefined references.
---

# Float Searchability Check

## Why this exists

A submitted PDF contained the body-text reference `(Ta-ble 2)` — TeX had hyphenated the word across a line break. The publisher's automated technical check searched the PDF for the string `Table 2`, found only the caption, and bounced the paper for an **"undefined reference"**. The reference existed; it was just invisible to a full-text search. The same manuscript also had a Table and a Figure with **no in-text callout at all** — not flagged that time, but the same class of desk-reject risk.

Publishers run mechanical checks on the PDF text layer. Simulate those checks yourself before they do.

## Procedure

1. **Extract the full text layer** of the compiled PDF (e.g. with `pypdf` in Python):

   ```python
   from pypdf import PdfReader
   text = "\n".join((p.extract_text() or "") for p in PdfReader("paper.pdf").pages)
   ```

2. **For each float number** (`Table 1` / `Tab. 1`, `Figure 2` / `Fig. 2`, `Algorithm 1` / `Alg. 1`, including subfigures like `Figure 2a` and plural/range citations like `Tables 1–3`) verify three independent things:

   | check | what it means |
   |---|---|
   | **caption** | a caption line exists (e.g. `Table 2:`, `Fig. 2.`, `Table 2 —`, or a standalone `Table 2` header) |
   | **callout** | at least one reference occurs in the body text outside the caption |
   | **searchable** | an intact body callout occurs **within a single line** of the raw extracted text (what Ctrl+F actually sees) |

3. **Grade searchability failures**:
   - complete word broken across a line break (`Table\n2`) → WARN: some PDF viewers still find it
   - hyphenated break that only re-joins after stripping line breaks (`Ta-\nble 2`, including soft hyphens) → **FAIL**: searchers and publisher scripts cannot see it at all
4. **Check numbering continuity**: `Figure 1` and `Figure 3` with no `Figure 2` means a float was deleted without renumbering — reviewers notice.
5. **Spot-check patterns outside the default parser**: Roman numerals (`TABLE I`), supplementary/appendix floats (`Table S1`, `Fig. A2`), non-English labels (`表 1`, `图 1`), and tightly packed two-column layouts where `pypdf` merges columns on one line should be spot-checked directly.
6. **Fix FAILs in the LaTeX source**: a callout that lands on a line-break position must be pinned with `\mbox{Table~\ref{tab:main}}` so TeX cannot hyphenate it. Recompile and re-check.
7. **Every float needs a body callout**. A table or figure never referenced from the text is treated by reviewers as data padding. Add a sentence that cites it and states what it shows.

## Automation

```bash
pip install git+https://github.com/zzzf1ame/paper-check
pcheck floatcheck manuscript.pdf
```

## Report format

One line per float: PASS / WARN / FAIL with caption / callouts / searchable status, plus any numbering gaps. FAILs are submission blockers; WARNs are strong recommendations.

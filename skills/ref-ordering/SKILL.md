---
name: ref-ordering
description: Detect and fix citation numbering errors in numeric-citation manuscripts — reordered references, hand-typed citation numbers, and table/figure numbering that disagrees with first-mention order. Use after any reference reordering, deletion, or style conversion, and before submitting manuscripts that use numbered citation styles.
---

# Reference Ordering & Renumbering

## Why this exists

In one manuscript converted to a numbered citation style, a script-based audit found **two references whose order was swapped** and **two floats whose numbering disagreed with their appearance order** — both invisible to the author who had renumbered by hand. Hand-written citation numbers (`[12]`) are essentially guaranteed to drift once anything is inserted or deleted.

## Rule

For numbered citation styles, the manuscript source must carry **citation keys** (`\cite{key}` / `\parencite{key}` / `[@key]`), never literal numbers (`[12]`). Let BibTeX/biblatex generate numbers automatically from first-mention order (e.g. `unsrt`, `IEEEtran`, `sn-vancouver`, or `biblatex` with `sorting=none`), and keep each float kind (`table`, `figure`, `algorithm`) placed in its own first-mention order.

## Procedure

1. **Run the bundled audit script** (`scripts/renumber_refs.py` inside this skill folder; also accessible from the repo root as `tools/renumber_refs.py`) on the `.tex` entry file:

   ```bash
   python scripts/renumber_refs.py main.tex --bib references.bib
   ```

   It expands `\input{...}` / `\include{...}` automatically (use `--no-expand` to scan only the listed files), supports both `natbib` (`\cite`, `\citep`, `\citet`) and `biblatex` (`\parencite`, `\textcite`, `\autocite`), handles `cleveref` (`\cref`, `\Cref`), and ignores `@string`/`@preamble`/`@comment` entries in `.bib` files. It reports:
   - first-mention ordering of every citation key (with file and line number)
   - citation keys used in the text but undefined in the `.bib` (will render as `[?]`)
   - keys defined in the `.bib` but never cited (respecting `\nocite`)
   - literal hand-typed numeric citations such as `[12]` or `[1-3]` left in prose
   - float environments (`table`, `figure`, `algorithm`, checked independently per kind) placed after another float of the same kind that is cited later

2. **Fix undefined keys and literal numbers first** — undefined keys produce `[?]` in the compiled PDF, and literal `[12]` silently breaks whenever an earlier citation is added or removed.
3. **Resolve same-kind float order disagreements** — if the reader meets Figure 3 before Figure 2, either move the float environment or move the paragraph that first cites it. (Table and Figure counters are independent and do not conflict with each other.)
4. **Recompile and verify the rendered PDF** — BibTeX/biblatex updates reference numbers on recompile; check shared citations like `\cite{a,b,c}` and re-run `float-check` afterwards.

## Report format

Lists, not prose: undefined keys, unused keys, literal numeric citations, and float-order conflicts — each with file/line number. Zero items = clean (exit code `0`).

#!/usr/bin/env python
"""Audit citation and float ordering in LaTeX manuscripts.

Reports, with file and line numbers:

* the first-mention ordering of every citation key (``\\cite{...}``,
  ``\\citep{...}``, ``\\citet{...}``, ``\\parencite{...}``, ``\\textcite{...}``,
  ``\\autocite{...}``, ...) — the order a numbered style will assign
* citation keys used in the text but missing from the ``.bib`` file (these
  render as ``[?]``)
* keys defined in the ``.bib`` (ignoring ``@string``/``@preamble``/``@comment``)
  but never cited
* literal hand-typed numeric citations like ``[12]`` or ``[1-3]`` in prose
* float ordering conflicts within each float kind (``table``, ``figure``,
  ``algorithm`` checked separately): an environment placed *after* another of
  the same kind even though the text cites it *first*

Automatically expands ``\\input{...}`` and ``\\include{...}`` unless
``--no-expand`` is given. LaTeX comments (``%`` preceded by an even number of
backslashes) are stripped before scanning.

Usage:
    python renumber_refs.py main.tex [--bib references.bib] [--no-expand]

Exit code 0 = clean, 1 = findings reported. No files are modified.
"""

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

CITE_RE = re.compile(
    r"\\(?:(?:paren|text|auto|foot|full|super|smart)?cite[a-zA-Z]*)\*?"
    r"(?:\[[^\]]*\]){0,2}\{([^{}]*)\}"
)
NOCITE_RE = re.compile(r"\\nocite\{([^{}]*)\}")
LABEL_RE = re.compile(r"\\label\{([^{}]*)\}")
REF_RE = re.compile(
    r"\\(?:[aA]uto|[pP]age|[eE]q|[nN]ame|[cCvV]|[fF]ig|[tT]ab)?[rR]ef\*?\{([^{}]*)\}"
)
BIBKEY_RE = re.compile(r"@([a-zA-Z]+)\s*[{(]\s*([^,\s{}()]+)")
META_BIB_TYPES = frozenset({"comment", "preamble", "string"})
FLOAT_BEGIN_RE = re.compile(r"\\begin\{(table|figure|algorithm)\*?\}")
SUBFLOAT_RE = re.compile(
    r"\\begin\{(sub(?:figure|table))\*?\}.*?\\end\{\1\*?\}", re.S
)
INPUT_RE = re.compile(r"\\(?:input|include)\{([^{}]+)\}")

# Strip math segments and optional command arguments before looking for
# hand-typed numeric citations like [12] or [1, 2] or [1-3].
_DISPLAY_MATH_RE = re.compile(r"\$\$.*?\$\$|\\\[.*?\\\]", re.S)
_INLINE_MATH_RE = re.compile(r"(?<!\\)\$[^$\n]+\$|\\\(.*?\\\)", re.S)
_CMD_OPT_ARG_RE = re.compile(
    r"(\\[a-zA-Z@]+\*?(?:\{[^{}]*\})*(?:\[[^\]]*\])*)\[[^\]]*\]"
)
_LINEBREAK_OPT_RE = re.compile(r"\\\\\[[^\]]*\]")
_LITERAL_CITE_RE = re.compile(
    r"(?<![\\A-Za-z0-9_}\]])\[\s*([1-9]\d*(?:\s*(?:[-–—,]\s*[1-9]\d*))*)\s*\]"
)


def strip_comments(text: str) -> str:
    """Strip LaTeX comments (``%`` preceded by an even number of backslashes)."""
    return re.sub(r"(?m)((?:^|[^\\])(?:\\\\)*)%.*", r"\1", text)


def _blank_preserving_newlines(m: re.Match) -> str:
    return re.sub(r"[^\n]", " ", m.group(0))


def expand_inputs(
    tex_path: Path,
    root_dir: Path,
    visited: Optional[Set[Path]] = None,
    warnings: Optional[List[str]] = None,
) -> List[Tuple[str, int, str]]:
    """Read *tex_path* and recursively expand ``\\input`` / ``\\include``."""
    if visited is None:
        visited = set()
    if warnings is None:
        warnings = []

    resolved = tex_path.resolve()
    if resolved in visited:
        return []
    visited.add(resolved)

    raw = tex_path.read_text(encoding="utf-8", errors="replace")
    cleaned = strip_comments(raw)
    lines: List[Tuple[str, int, str]] = []

    for lineno, line in enumerate(cleaned.splitlines(), start=1):
        m = INPUT_RE.search(line)
        if not m:
            lines.append((str(tex_path), lineno, line))
            continue

        # Preserve any text before/after the \input on the same line
        before = line[: m.start()]
        after = line[m.end() :]
        if before.strip():
            lines.append((str(tex_path), lineno, before))

        target = m.group(1).strip()
        candidates = [
            root_dir / target,
            root_dir / (target + ".tex"),
            tex_path.parent / target,
            tex_path.parent / (target + ".tex"),
        ]
        found = next((c for c in candidates if c.is_file()), None)
        if found is not None:
            lines.extend(expand_inputs(found, root_dir, visited, warnings))
        else:
            warnings.append(
                f"could not resolve \\input{{{target}}} referenced at {tex_path}:{lineno}"
            )

        if after.strip():
            lines.append((str(tex_path), lineno, after))

    return lines


def find_line(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def citation_order(text: str) -> Tuple[List[str], Dict[str, int]]:
    """First-mention ordered citation keys with 1-based line numbers."""
    order: List[str] = []
    first_line: Dict[str, int] = {}
    for m in CITE_RE.finditer(text):
        for raw in m.group(1).split(","):
            key = raw.strip()
            if not key:
                continue
            if key not in first_line:
                first_line[key] = find_line(text, m.start())
                order.append(key)
    return order, first_line


def nocite_keys(text: str) -> Set[str]:
    """Return keys referenced via ``\\nocite{...}`` (including ``*``)."""
    keys: Set[str] = set()
    for m in NOCITE_RE.finditer(text):
        for raw in m.group(1).split(","):
            key = raw.strip()
            if key:
                keys.add(key)
    return keys


def bib_keys(bib_path: Path) -> List[str]:
    """Extract citation keys from a ``.bib`` file, ignoring meta-entries."""
    text = bib_path.read_text(encoding="utf-8", errors="replace")
    return [
        m.group(2).strip()
        for m in BIBKEY_RE.finditer(text)
        if m.group(1).lower() not in META_BIB_TYPES
    ]


def literal_numeric_citations(text: str) -> List[Tuple[str, int]]:
    """Detect likely hand-typed numeric citations like ``[12]`` or ``[1-3]``."""
    masked = _DISPLAY_MATH_RE.sub(_blank_preserving_newlines, text)
    masked = _INLINE_MATH_RE.sub(_blank_preserving_newlines, masked)
    masked = _LINEBREAK_OPT_RE.sub(_blank_preserving_newlines, masked)
    # Repeatedly strip optional arguments attached to LaTeX commands
    prev = None
    while prev != masked:
        prev = masked
        masked = _CMD_OPT_ARG_RE.sub(
            lambda m: m.group(1) + re.sub(r"[^\n]", " ", m.group(0)[len(m.group(1)):]),
            masked,
        )

    hits: List[Tuple[str, int]] = []
    for m in _LITERAL_CITE_RE.finditer(masked):
        hits.append((f"[{m.group(1)}]", find_line(masked, m.start())))
    return hits


def float_conflicts(text: str) -> List[str]:
    """Float placement order vs first ``\\ref`` mention order (per float kind)."""
    # Group placed floats strictly by kind (table, figure, algorithm) because
    # each float kind maintains an independent numbering sequence in LaTeX.
    placed_by_kind: Dict[str, List[Tuple[str, int]]] = {}
    all_float_labels: Set[str] = set()

    for env in FLOAT_BEGIN_RE.finditer(text):
        kind = env.group(1)
        end_m = re.search(r"\\end\{" + kind + r"\*?\}", text[env.end() :])
        end = env.end() + (end_m.end() if end_m else 0)
        body = text[env.end() : end]

        # Prefer the main float label outside subfigure/subtable blocks
        outer_body = SUBFLOAT_RE.sub("", body)
        labels = LABEL_RE.findall(outer_body) or LABEL_RE.findall(body)
        if labels:
            main_label = labels[0].strip()
            placed_by_kind.setdefault(kind, []).append((main_label, env.start()))
            all_float_labels.add(main_label)

    # First mention position of every float label in the text.
    # Use (match_start, key_index) so multi-key refs like \cref{fig:b,fig:a}
    # preserve left-to-right order within the same command.
    ref_pos: Dict[str, Tuple[int, int]] = {}
    for m in REF_RE.finditer(text):
        for idx, raw in enumerate(m.group(1).split(",")):
            key = raw.strip()
            if key in all_float_labels and key not in ref_pos:
                ref_pos[key] = (m.start(), idx)

    conflicts: List[str] = []
    for kind, placed in placed_by_kind.items():
        placed.sort(key=lambda t: t[1])
        placed_keys = [p[0] for p in placed]
        # Report at most once per late-placed float `b`: find the earliest
        # earlier-placed float `a` of the same kind that `b` precedes in text.
        for j, b in enumerate(placed_keys):
            if b not in ref_pos:
                continue
            for a in placed_keys[:j]:
                if a in ref_pos and ref_pos[b] < ref_pos[a]:
                    conflicts.append(
                        f"{b} is cited before {a} in the text, but its {kind} "
                        f"environment is placed after {a}'s — readers meet {b} late"
                    )
                    break
    return conflicts


def _format_loc(line_no: int, origins: Optional[List[Tuple[str, int]]]) -> str:
    if origins and 1 <= line_no <= len(origins):
        fname, orig_line = origins[line_no - 1]
        return f"{fname}:{orig_line}"
    return f"line {line_no}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tex", nargs="+", help=".tex file(s), concatenated in order")
    ap.add_argument(
        "--bib",
        action="append",
        default=[],
        help=".bib file(s) for defined/unused key check",
    )
    ap.add_argument(
        "--no-expand",
        action="store_true",
        help="do not follow \\input / \\include directives",
    )
    args = ap.parse_args(argv)

    origins: List[Tuple[str, int]] = []
    raw_lines: List[str] = []
    expand_warnings: List[str] = []

    for f in args.tex:
        p = Path(f)
        if args.no_expand:
            cleaned = strip_comments(p.read_text(encoding="utf-8", errors="replace"))
            for lineno, line in enumerate(cleaned.splitlines(), start=1):
                origins.append((str(p), lineno))
                raw_lines.append(line)
        else:
            for src, lineno, line in expand_inputs(p, p.parent, set(), expand_warnings):
                origins.append((src, lineno))
                raw_lines.append(line)

    text = "\n".join(raw_lines)
    multi_file = len({src for src, _ in origins}) > 1

    order, first_line = citation_order(text)
    print(f"citation first-mention order ({len(order)} keys):")
    for i, key in enumerate(order, 1):
        loc = (
            _format_loc(first_line[key], origins)
            if multi_file
            else f"line {first_line[key]}"
        )
        print(f"  [{i:>3}] {key:<40} first cited at {loc}")

    findings: List[str] = []
    notes: List[str] = []

    for w in expand_warnings:
        notes.append("NOTE: " + w)

    bib_set: Set[str] = set()
    for b in args.bib:
        bib_set.update(bib_keys(Path(b)))
    if bib_set:
        nc = nocite_keys(text)
        undefined = [k for k in order if k not in bib_set]
        if "*" in nc:
            unused: List[str] = []
        else:
            unused = sorted(bib_set - set(order) - nc)
        if undefined:
            findings.append(
                "UNDEFINED (cited but not in .bib, will render as [?]): "
                + ", ".join(undefined)
            )
        if unused:
            findings.append("UNUSED (in .bib but never cited): " + ", ".join(unused))
    else:
        notes.append("NOTE: no --bib given; undefined/unused key check skipped")

    for lit, lineno in literal_numeric_citations(text):
        loc = _format_loc(lineno, origins) if multi_file else f"line {lineno}"
        findings.append(
            f"LITERAL NUMERIC CITATION (replace with \\cite{{key}}): {lit} at {loc}"
        )

    findings.extend(float_conflicts(text))

    print()
    for n in notes:
        print("--", n)
    if findings:
        for f_msg in findings:
            print("!!", f_msg)
        return 1
    print("clean: no ordering findings")
    return 0


if __name__ == "__main__":
    sys.exit(main())

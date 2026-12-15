#!/usr/bin/env python
"""Audit citation ordering in LaTeX manuscripts that use numeric citation styles.

Reports, with line numbers:

* the first-mention ordering of every citation key (``\\cite{...}``,
  ``\\citep{...}``, ``\\citet{...}``, ...) — the order a numbered style will
  assign
* citation keys used in the text but missing from the ``.bib`` file (these
  render as ``[?]``)
* keys defined in the ``.bib`` but never cited
* float ordering conflicts: a ``table``/``figure`` environment that is
  placed *after* another one even though the text cites it *first*
  (the reader meets Figure 3 before Figure 2)

Comments (``%`` to end of line) are stripped before scanning.

Usage:
    python renumber_refs.py main.tex [--bib references.bib]

Exit code 0 = clean, 1 = findings reported. No files are modified.
"""

import argparse
import re
import sys
from pathlib import Path

CITE_RE = re.compile(
    r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\]){0,2}\{([^{}]*)\}"
)
LABEL_RE = re.compile(r"\\label\{([^{}]*)\}")
REF_RE = re.compile(r"\\(?:auto|page|eq)?ref\{([^{}]*)\}")
BIBKEY_RE = re.compile(r"@\w+\s*[{(]\s*([^,\s{}()]+)")
FLOAT_BEGIN_RE = re.compile(r"\\begin\{(table|figure)\*?\}")


def strip_comments(text: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", text)


def find_line(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def citation_order(text: str):
    """First-mention ordered citation keys with line numbers."""
    order = []
    first_line = {}
    for m in CITE_RE.finditer(text):
        for raw in m.group(1).split(","):
            key = raw.strip()
            if not key:
                continue
            if key not in first_line:
                first_line[key] = find_line(text, m.start())
                order.append(key)
    return order, first_line


def bib_keys(bib_path: Path):
    return [m.group(1).strip() for m in BIBKEY_RE.finditer(bib_path.read_text(encoding="utf-8", errors="replace"))]


def float_conflicts(text: str):
    """Float placement order vs first \\ref mention order."""
    # float placement order = order of (label, position) inside float envs
    placed = []
    for env in FLOAT_BEGIN_RE.finditer(text):
        kind = env.group(1)
        end_m = re.search(r"\\end\{" + kind + r"\*?\}", text[env.end():])
        end = env.end() + (end_m.end() if end_m else 0)
        labels = LABEL_RE.findall(text[env.end():end])
        if labels:
            placed.append((labels[0], env.start(), kind))
    placed.sort(key=lambda t: t[1])

    # first mention order of those labels in the running text
    ref_pos = {}
    for m in REF_RE.finditer(text):
        key = m.group(1)
        if key in dict((p[0], None) for p in placed) and key not in ref_pos:
            ref_pos[key] = m.start()

    ref_order = sorted(
        (k for k in ref_pos), key=lambda k: ref_pos[k]
    )
    placed_keys = [p[0] for p in placed]
    conflicts = []
    # any label pair whose placement order disagrees with mention order
    for i, a in enumerate(placed_keys):
        for b in placed_keys[i + 1:]:
            if (
                a in ref_pos
                and b in ref_pos
                and ref_pos[b] < ref_pos[a]
            ):
                conflicts.append(
                    f"{b} is cited before {a} in the text, but its {dict((p[0], p[2]) for p in placed)[b]} environment is placed after {a}'s — readers meet {b} late"
                )
                break  # one report per late float
    return conflicts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tex", nargs="+", help=".tex file(s), concatenated in order")
    ap.add_argument("--bib", action="append", default=[], help=".bib file(s) for defined-key check")
    args = ap.parse_args(argv)

    text = ""
    for f in args.tex:
        text += Path(f).read_text(encoding="utf-8", errors="replace") + "\n"
    text = strip_comments(text)

    order, first_line = citation_order(text)
    print(f"citation first-mention order ({len(order)} keys):")
    for i, key in enumerate(order, 1):
        print(f"  [{i:>3}] {key:<40} first cited at line {first_line[key]}")

    findings = []

    bib_set = set()
    for b in args.bib:
        bib_set.update(bib_keys(Path(b)))
    if bib_set:
        undefined = [k for k in order if k not in bib_set]
        unused = sorted(bib_set - set(order))
        if undefined:
            findings.append(
                "UNDEFINED (cited but not in .bib, will render as [?]): "
                + ", ".join(undefined)
            )
        if unused:
            findings.append("UNUSED (in .bib but never cited): " + ", ".join(unused))
    else:
        findings.append("NOTE: no --bib given; undefined/unused key check skipped")

    conflicts = float_conflicts(text)
    findings.extend(conflicts)

    print()
    if findings:
        for f in findings:
            print("!!", f)
        sys.exit(1)
    print("clean: no ordering findings")
    sys.exit(0)


if __name__ == "__main__":
    main()

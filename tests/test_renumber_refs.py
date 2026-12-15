"""Regression tests for skills/ref-ordering/scripts/renumber_refs.py.

Run: python tests/test_renumber_refs.py
"""

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "ref-ordering" / "scripts" / "renumber_refs.py"
WRAPPER = ROOT / "tools" / "renumber_refs.py"

sys.path.insert(0, str(SCRIPT.parent))
import renumber_refs as rr  # noqa: E402

failures = []


def check(name, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {name}" + (f" - {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(name)


# 1. Comment stripping: \% preserved, \\% stripped
s1 = rr.strip_comments("100\\% accurate % \\cite{ignored}\nrow1 & val \\\\% \\cite{also_ignored}\n")
check("strip_comments keeps \\% and strips \\\\% comments",
      "100\\% accurate" in s1 and "ignored" not in s1 and "also_ignored" not in s1,
      repr(s1))

# 2. Cross-kind floats (table vs figure) must NOT conflict
tex_cross = r"""
We show Table~\ref{tab:1} first, then Figure~\ref{fig:1}.
\begin{figure}\caption{F1}\label{fig:1}\end{figure}
\begin{table}\caption{T1}\label{tab:1}\end{table}
"""
check("table vs figure independent placement -> no conflict",
      rr.float_conflicts(tex_cross) == [], str(rr.float_conflicts(tex_cross)))

# 3. Same-kind conflict with cleveref and subfigure
tex_sub = r"""
We refer to \cref{fig:second,fig:first}.
\begin{figure}
  \begin{subfigure}\label{fig:subA}\end{subfigure}
  \caption{First}\label{fig:first}
\end{figure}
\begin{figure}\caption{Second}\label{fig:second}\end{figure}
"""
conf = rr.float_conflicts(tex_sub)
check("cleveref + subfigure detects fig:second before fig:first",
      len(conf) == 1 and "fig:second" in conf[0] and "fig:first" in conf[0],
      str(conf))

# 4. Two late floats both reported (once each)
tex_two_late = r"""
See \ref{fig:2}, \ref{fig:3}, then \ref{fig:1}.
\begin{figure}\caption{1}\label{fig:1}\end{figure}
\begin{figure}\caption{2}\label{fig:2}\end{figure}
\begin{figure}\caption{3}\label{fig:3}\end{figure}
"""
conf2 = rr.float_conflicts(tex_two_late)
check("reports both late floats (fig:2 and fig:3) once each",
      len(conf2) == 2 and any("fig:2" in c for c in conf2) and any("fig:3" in c for c in conf2),
      str(conf2))

# 5. biblatex citations (\parencite, \textcite, \autocite)
tex_bl = r"See \parencite{a, b}, \textcite{c}, and \autocite[p.2]{a}."
order, _ = rr.citation_order(tex_bl)
check("biblatex cite commands parsed in order", order == ["a", "b", "c"], str(order))

# 6. @string / @preamble / @comment ignored in bib_keys
with tempfile.TemporaryDirectory() as td:
    td_path = Path(td)
    bib_p = td_path / "refs.bib"
    bib_p.write_text(
        '@string{cvpr = {CVPR}}\n@preamble{"P"}\n@comment{ignored}\n@article{real, title={T}}\n',
        encoding="utf-8",
    )
    keys = rr.bib_keys(bib_p)
    check("bib_keys skips @string/@preamble/@comment", keys == ["real"], str(keys))

    # 7. \input expansion across files + clean exit 0 without --bib
    sec_p = td_path / "sec1.tex"
    sec_p.write_text("Included cites \\cite{real}.\n", encoding="utf-8")
    main_p = td_path / "main.tex"
    main_p.write_text("\\begin{document}\n\\input{sec1}\n\\end{document}\n", encoding="utf-8")

    rc_no_bib = rr.main([str(main_p)])
    check("clean tex without --bib exits 0 (NOTE is not a failure)", rc_no_bib == 0, f"rc={rc_no_bib}")

    rc_with_bib = rr.main([str(main_p), "--bib", str(bib_p)])
    check("\\input expansion finds \\cite{real} and exits 0 with bib", rc_with_bib == 0, f"rc={rc_with_bib}")

# 8. Literal numeric citations detected, LaTeX optional args and math ignored
tex_lit = (
    "\\newcommand{\\foo}[1]{#1}\n"
    "\\begin{figure}[t] $x[1] + y[2]$ \\end{figure}\n"
    "Previous work [12] and [3-5] showed gains.\n"
)
lits = rr.literal_numeric_citations(tex_lit)
check("literal numeric citations caught without false positives on [1] / $x[1]$",
      [x[0] for x in lits] == ["[12]", "[3-5]"], str(lits))

# 9. Sample fixture via tools/renumber_refs.py shim still exits 1 with findings
proc = subprocess.run(
    [sys.executable, str(WRAPPER), str(ROOT / "tests" / "sample.tex"), "--bib", str(ROOT / "tests" / "sample.bib")],
    capture_output=True, text=True,
)
check("tools/renumber_refs.py shim exits 1 on sample.tex",
      proc.returncode == 1 and "UNDEFINED" in proc.stdout and "UNUSED" in proc.stdout and "fig:curve" in proc.stdout,
      f"rc={proc.returncode}\n{proc.stdout}\n{proc.stderr}")

print()
if failures:
    print(f"{len(failures)} test(s) FAILED: {failures}")
    sys.exit(1)
print("all renumber_refs tests passed")

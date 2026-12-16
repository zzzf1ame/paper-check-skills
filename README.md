# paper-check-skills

[![Skills: 8](https://img.shields.io/badge/skills-8-black.svg)](#the-skills)
[![Companion CLI: paper-check v0.2.0](https://img.shields.io/badge/CLI-paper--check%20v0.2.0-blue.svg)](https://github.com/zzzf1ame/paper-check)
[![License: MIT](https://img.shields.io/badge/License-MIT-black.svg)](LICENSE)

Agent skills that catch the mistakes publishers and reviewers catch — **before they do**.

Every skill in this pack comes from a real submission incident: a fabricated DOI that neither Crossref nor the DOI registry had ever heard of, a body-text reference TeX hyphenated into `(Ta-ble 2)` that a publisher's search script couldn't see, four claims hung on a source whose abstract never said any of them, a pure count silently converted into "229%" by a careless find-replace. None of these are hypothetical. All of them are detectable in advance.

This is **not** a writing-coach pack. It is a pre-submission verification pack: mechanical, evidence-based checks with honest PASS/FAIL verdicts.

Companion CLI: [paper-check](https://github.com/zzzf1ame/paper-check) — the skills tell your agent *when* and *what* to check; the CLI does the mechanical parts (DOI verification with Crossref + DataCite/doiRA fallback, PDF float searchability) as one command.

## The skills

| skill | catches | real incident it came from |
|---|---|---|
| [`doi-verify`](skills/doi-verify/) | fabricated / mistyped DOIs; DOIs pointing to a different paper; entries missing a DOI field | `10.1002/hep4.70412` — plausible-looking, **does not exist**; submitting it would have been misconduct |
| [`float-check`](skills/float-check/) | uncited floats; references invisible to full-text search | `(Ta-ble 2)` — bounced by Springer's technical check for "undefined reference"; two floats had no callout at all |
| [`citation-accuracy`](skills/citation-accuracy/) | overcitation: claims a source never made | one source carried four claims (titer changes, survival figures, antibody combos, drug lists) that its abstract never contained |
| [`bib-fields`](skills/bib-fields/) | wrong journal names, wrong years, conflicting volume numbers | DOI tail `2023254` read as 2023 — actually published 2024, issue 2; two platforms disagreed on the volume |
| [`ref-ordering`](skills/ref-ordering/) | hand-typed citation numbers; undefined/unused keys; same-kind floats numbered against mention order | an audit found two swapped references and two mis-ordered floats after a "careful" manual renumbering |
| [`number-integrity`](skills/number-integrity/) | counts wearing percent signs; statistics wrongly back-derived from averages; stale numbers across drafts | "229 of 1,025" became "229%" in a bulk replace — invisible in `.tex` source, found only in extracted PDF text |
| [`claim-attribution`](skills/claim-attribution/) | unqualified causal language over multi-factor comparisons | two settings differed in classes, dimensions, missingness and size at once; the text credited one factor |
| [`submission-audit`](skills/submission-audit/) | everything above, as a two-phase final gate | composes the pack + declarations + suggested-reviewer independence into a single gate table |

## Install

The skills follow the open [SKILL.md](https://github.com/anthropics/skills) format and work with any agent that reads it (Claude Code, Codex, Gemini CLI, Cursor, ...). Each skill folder is self-contained (including `skills/ref-ordering/scripts/renumber_refs.py`).

```bash
git clone https://github.com/zzzf1ame/paper-check-skills.git

# Claude Code — project level
mkdir -p .claude/skills && cp -r paper-check-skills/skills/* .claude/skills/

# Claude Code — user level
cp -r paper-check-skills/skills/* ~/.claude/skills/
```

Or copy individual skill folders — they are independent. Your agent loads a skill automatically when the task matches its description (e.g. "prepare this manuscript for submission" triggers `submission-audit`).

## The companion CLI

Three mechanical skills (`doi-verify`, `float-check`, `ref-ordering`) are backed by [paper-check v0.2.0](https://github.com/zzzf1ame/paper-check) so deterministic checks run identically every session:

```bash
pip install git+https://github.com/zzzf1ame/paper-check

# Unified one-command pre-submission gate (PDF + multi-file LaTeX + live DOIs)
pcheck audit --pdf manuscript.pdf --tex main.tex --bib references.bib --strict

# Or run individual verifiers
pcheck refcheck -f references.bib --strict   # Crossref + doiRA/DataCite fallback + title match + NO_DOI
pcheck floatcheck manuscript.pdf             # caption / callout / searchability (incl. IEEE TABLE I, T1 dashes)
pcheck texcheck main.tex --bib references.bib # multi-file \input, biblatex/natbib, cleveref, float order
```

The skills teach the agent the *procedure and the judgment calls*; the CLI guarantees the *deterministic parts* run identically every time.

## 中文说明

这是一套**投稿前核验**的 Agent Skills（兼容 Claude Code / Codex / Gemini CLI / Cursor）。

它不是写作指导——是把你投稿前应该做的机械核验交给 agent：DOI 是否真实存在（支持 Crossref 及 DataCite/doiRA 兜底，并显式标出缺失 DOI 的条目）且与标题对应、编译后的 PDF 里每个图表是否被正文引用且全文可检索、引用是否超出原文支持范围、期刊名/年份/卷号是否抄对、编号与同类型图表顺序是否错位、批量改数字后计数有没有被误加百分号、多因素对比有没有被写成单一因果。

每条规则都来自一次真实的投稿事故（幻觉 DOI、`(Ta-ble 2)` 断词退稿、过度引用、著录字段连环错），不是理论清单。配套 CLI [paper-check](https://github.com/zzzf1ame/paper-check) 负责 DOI 核验和 PDF 表图检查的机械执行，skills 负责"何时查、怎么判"。`ref-ordering` 自带审计脚本 `skills/ref-ordering/scripts/renumber_refs.py`，按目录复制即可直接使用。

## Tests

```bash
python tests/test_renumber_refs.py                                       # full regression suite
python tools/renumber_refs.py tests/sample.tex --bib tests/sample.bib    # expects findings, exit 1
```

## License

MIT

#!/usr/bin/env python
"""Repo-root wrapper for ``skills/ref-ordering/scripts/renumber_refs.py``.

The authoritative script lives inside ``skills/ref-ordering/scripts/`` so that
installing ``skills/*`` keeps the skill self-contained. This shim preserves
backwards compatibility for ``python tools/renumber_refs.py ...``.
"""

import importlib.util
import sys
from pathlib import Path

_SCRIPT = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "ref-ordering"
    / "scripts"
    / "renumber_refs.py"
)
_SPEC = importlib.util.spec_from_file_location("_renumber_refs_impl", _SCRIPT)
assert _SPEC is not None and _SPEC.loader is not None
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

# Re-export public helpers for any direct imports
strip_comments = _MOD.strip_comments
expand_inputs = _MOD.expand_inputs
citation_order = _MOD.citation_order
nocite_keys = _MOD.nocite_keys
bib_keys = _MOD.bib_keys
literal_numeric_citations = _MOD.literal_numeric_citations
float_conflicts = _MOD.float_conflicts
main = _MOD.main

if __name__ == "__main__":
    sys.exit(main())

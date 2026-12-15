---
name: bib-fields
description: Verify bibliographic fields (journal name, publication year, volume, pages) against authoritative sources. Use when finalizing a bibliography, when references come from mixed sources (DOI databases, regional indexes, PDFs), or after fixing DOI failures — a real DOI can still carry wrong transcribed fields.
---

# Bibliography Field Verification

## Why this exists

Two consecutive errors in one manuscript: the journal name was wrong in one reference and the publication year was wrong in another. Both DOIs existed and resolved correctly — existence checks pass while transcribed fields are wrong. In one case two authoritative platforms disagreed about the volume number (39 vs 38): the journal's own printed table of contents was the deciding source.

## Procedure

1. **Journal name**: derive it from the DOI prefix when possible, not from memory. Chinese journals embed the ISSN in the DOI — `10.7507/1007-9424.xxxx` → ISSN `1007-9424` → 中国普外基础与临床杂志. Crossref returns `container-title` for indexed journals; for non-indexed journals, resolve the DOI and read the landing page.
2. **Publication year**: the trailing digits of a Chinese DOI (`...2023254`) are a **submission/registration number**, not the publication year. One such DOI registered in 2023 was actually published in 2024, issue 2. Confirm the year on the journal's own table of contents (issue page), not from the DOI, not from aggregator metadata.
3. **Volume conflicts**: when two platforms report different volumes for the same article, prefer the journal's printed table of contents and record a note about the conflict. Do not silently pick either aggregator.
4. **Author names**: check surname/given-name order against the journal's own citation format. CJK names transcribed into pinyin and reversed are a classic copy-paste artifact.
5. **Pages/article numbers**: confirm format matches the target journal's style (page ranges vs e-locators like `e70412`).

## Escalation

When a field cannot be confirmed from the journal's own pages and two authoritative sources disagree, mark the reference **UNRESOLVED** in the check report with the two conflicting values — never guess. An honest unresolved flag costs nothing; a wrong field costs a reviewer's trust.

## Report format

Per reference: field | manuscript value | authoritative value | source of truth (Crossref / journal ToC / landing page). Only references with at least one mismatch need fixing.

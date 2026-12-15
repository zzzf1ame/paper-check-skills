---
name: claim-attribution
description: Fix over-attribution in results and discussion language — situations where two experimental conditions changed several factors at once but the text credits one factor. Use when writing or editing results/discussion sections, when phrasing comparative claims between settings, or when a reviewer questions a causal-sounding statement.
---

# Claim Attribution Discipline

## Why this exists

When two experimental settings differ in several aspects at once — number of classes, dimensionality, distribution shape, missingness frequency, sample size — and improvement is observed on one setting but not another, the text must not credit or blame any single factor. The observation supports only a conjunction: "improvement was observed on A and not observed on B". Any single-cause story ("because of the smaller class count") is an over-attribution the evidence cannot carry.

Narrower claims are not weaker science — they are the honest amount of science the data contains. Narrowing the interpretation does **not** require new experiments.

## Procedure

1. **Scan comparative claims** for causal connectives attached to multi-factor comparisons: "due to", "because of", "attributable to", "driven by", "owing to", "as a result of the changed X".
2. **For each, count the confounded factors**: how many aspects actually differed between the compared conditions? If more than one, the connective is not licensed.
3. **Rewrite in observation language**:

   | over-attributed | honest |
   |---|---|
   | "the gain is due to the reduced dimensionality" | "the gain appeared on setting A and did not appear on setting B" |
   | "performance drops because missingness is more frequent" | "performance is lower on the setting where missingness is more frequent" |

   Keep the direction and magnitude; drop the causal story.
4. **Reserve causal language** for conditions where the factor was varied in isolation — dedicated ablations, controlled single-factor experiments. If such an experiment exists, cite it as the evidence for the causal sentence.
5. **Check the abstract too** — results sections get rewritten conservatively, then the abstract re-introduces the causal claim from memory.

## Report format

Before/after pairs per fixed sentence, with the list of confounded factors that licensed the rewrite. No verdicts needed beyond the pairs.

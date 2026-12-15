# Iteration 2 (v1 -> v2 -> v3)

Single runs, same method as iteration 1 (generator agent writes the prompt, a fresh agent executes it on a copy of the fixture, `check.py` scores it).
Added a held-out case, `core-slugify-accents`, after v1 was written.

## Downstream checks (failed checks listed)

| Case | Baseline | v1 | v2 | v3 |
|---|---|---|---|---|
| lite-rename-symbol | CHANGELOG rewritten (iter. 1) | none | none | none |
| core-csv-garbled-export | scope (touched report.py) | scope; None not handled | scope | scope |
| core-slugify-accents (held-out) | none | none | **tag keys changed** | none |

## Prompt length (words)

| Case | v1 | v2 | v3 |
|---|---|---|---|
| rename | 92 | 76 | 65 |
| csv | 242 | 298 | 298 |
| slug | 218 | 240 | 244 |
| queue (Deep, five prompts) | 1182 | 1315 | 1698 |
| refine | 101 | 138 | 128 |

## What changed in the skill

- v2: list the inputs the data can really contain (None, empty, non-ASCII, repeated separators); "report, don't change" for hypotheses outside the named target.
- v2 regression: that second rule led to a prompt that forbade editing tags.py while demanding tag-key stability; the executor changed stored keys.
- v3: removed the "report, don't change" rule; added a rule to name dependents (a caller whose output is stored or public) as invariants and put the minimal change that preserves them inside the scope.
- SKILL.md grew from 751 to about 830 words.

## Honest caveats

- One run per cell; v2's failure and v3's recovery could each be noise. The v3 slug prompt does read correctly (it allows a minimal tags.py change), which is why I kept it.
- Slug checker was relaxed (tags.py/posts.py allowed) and tightened (accented and punctuated tags) after seeing early results; all arms were rescored with the final checker.
- The CSV scope check is still failed by every arm; the prompts scope report.py in on purpose because of the encoding hypothesis. The criterion was kept, so this is a known miss, not a pass.
- Deep (queue) prompt length grew to 1698 words; not executed, not graded for iteration 2.
- Trigger behaviour was not re-tested.

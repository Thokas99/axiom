# zensical skill: results

Offline runs (no web tools), zensical 0.1.6 installed locally, 1 run per arm. Graded by rebuilding with `zensical build --strict` and checking the HTML or the written answer.

| Case | Baseline | Skill |
|---|---|---|
| mkdocs-migration-plugins | 3/6 | 6/6 |
| new-site-config-deploy | 7/7 | 7/7 |
| extensions-replace-defaults | 4/4 | 4/4 (iteration 2) |
| blog-callouts-snippets | 5/5 | 5/5 |

- Only the migration case separates the arms. Without the skill the agent said Zensical runs no MkDocs plugins, dropped awesome-pages for a hand-written nav, missed `mkdocstrings-python`, and expected errors where unknown plugins are silently ignored.
- The other cases are non-discriminating because the baseline can read the installed package (`zensical new`, `zensical/config.py`). Skill runs used fewer tool calls and less time (e.g. 6 vs 9 calls, 25 s vs 36 s on blog-callouts-snippets).
- Iteration 1 found the skill implied Mermaid needs config; the baseline correctly found it is a default. Fixed, then re-run.
- Iteration 2 found `--8<--` from outside the project needs `pymdownx.snippets` `base_path`; added to `references/authoring.md`.

Limitations: one run per arm, no significance; the analytics, offline and front matter docs pages could not be fetched.

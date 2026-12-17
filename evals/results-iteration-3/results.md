# Iteration 3 (v3 -> v4: shorter skill, real trigger test, 3 runs per arm)

Raw material in this folder: `prompts/<case>/<arm>/<k>.md` (the 18 generated prompts), `scores.json` (check.py output per run), `trigger-results.json`, `score_runs.py`.
Model for every agent (generators, executors): `sonnet`. Tests ran under a scratch venv with pytest 9.2.0 (system Python has no pytest), nothing was installed globally.

## 1. SKILL.md trim

Command: `wc -w skills/axiom/SKILL.md` -> **830 -> 753 words**; `python3 -m scripts.quick_validate skills/axiom` (skill-creator) -> "Skill is valid!". Folder still contains only `SKILL.md`.
Cuts were wording only plus one deleted sentence ("Say which level you chose in one line after the prompt"); the Reply format section still requires the level line. Kept verbatim in substance: the dependents rule, the input list (None, empty, non-ASCII, repeated separators), hypothesis phrasing, "scope as what the agent may touch", history records, Deep decomposition, refine rules. The frontmatter is unchanged.
The v4 text was used for every "skill" arm below. Not tested: whether the trim changes behaviour relative to v3 (no v3 arm was re-run).

## 2. Trigger test

Eval set: `evals/trigger/trigger-eval.json` (the task text says `evals/trigger-eval.json`; the file lives in `evals/trigger/`). 10 should-trigger (3 explicit: `/axiom`, "use AXIOM", "axiom lite"; 7 automatic) and 10 should-not (near-miss: do-it-directly, prompting theory, API code, translation...). 3 runs per query via skill-creator's `scripts/run_eval.py`.

Two harness problems had to be worked around before any number was usable:

| Attempt | Result | Why invalid |
|---|---|---|
| Default (`--num-workers 8`) | 0/30 positives, including `/axiom ...` | The globally installed `axiom:axiom` plugin gets invoked; the script only counts its own temp skill name. |
| `--setting-sources project` wrapper (drops the plugin), 6 workers | 2/30 positives | Each worker's temp skill has an identical description, so every `claude -p` sees up to 6 copies and usually calls a sibling's. |
| **4 separate project roots, 1 worker each, `--setting-sources project`** | **valid** | Each process sees exactly one temp skill. A probe of 3 parallel runs of one query gave 3/3 triggers in 14 s. |

Valid run (`PATH=<wrapper> PYTHONPATH=<skill-creator> python3 -m scripts.run_eval --eval-set eval.json --skill-path skills/axiom --num-workers 1 --timeout 90 --runs-per-query 3`, one process per slice of 5 queries; merged in `trigger-results.json`):

| Category | Triggered |
|---|---|
| Explicit (3 queries) | 9/9 runs |
| Automatic (7 queries) | 18/21 runs |
| Near-miss negatives (10 queries) | 0/30 runs |
| Queries passing (threshold 0.5) | 19/20 |

The one failing query is "this system prompt for our support bot is like 900 words ... can you tighten it up ... i'll paste it below" (0/3). The prompt it refers to is not actually pasted, so a direct "please paste it" reply is plausible. **Description not changed**: one miss in 20 with no held-out queries to confirm a tweak would be overfitting.
Limits: only the project-level skill was visible (the user's real skill set, e.g. superpowers/ponytail, was not loaded, so competition from other skills is untested); one eval set, written by the skill author; `claude -p` single-turn only.

## 3. Multi-run pass rates (3 runs per cell)

Method unchanged: generator agent reads SKILL.md (skill arm) or nothing (baseline) and writes a prompt for the case's request; a fresh executor agent runs that prompt on a copy of the fixture; `check.py` scores it. Baseline generators were told to use no skills; the global `axiom` plugin was installed in the session, which I could not rule out for baseline subagents.
`scripts` used: `score_runs.py` (calls each case's `check.py`).

| Case | Criterion | Baseline | Skill (v4) |
|---|---|---|---|
| rename | all criteria pass | 0/3 | 2/3 |
| | `changelog_untouched` / `no_stray_files` | 0/3 / 0/3 | 2/3 / 2/3 |
| | other 4 criteria | 3/3 | 3/3 |
| csv | all criteria, original scope key | 0/3 | 0/3 |
| | all criteria, scope key replaced (section 4) | 3/3 | 2/3 |
| | `none_becomes_empty` | 3/3 | 2/3 |
| slugify (held-out) | all criteria | 3/3 | 3/3 |

Mean prompt words (baseline -> skill): rename 199 -> 66, csv 379 -> 226, slugify 251 -> 187.

Reading, without overclaiming:
- n=3 per cell. Rename 2/3 vs 0/3 has Fisher exact p=0.40; csv 2/3 vs 3/3 p=1.0. Neither is evidence of a difference in pass rate. Slugify is at ceiling for both arms: the baseline prompts already protected `tag_key`, so this case does not discriminate.
- What the data does support: skill prompts are 25-67% shorter and no worse on slugify.
- Rename: the baseline prompts all told the executor to add a new CHANGELOG entry (the criterion demands the file untouched); skill prompts 1 and 3 said leave it, skill prompt 2 said add an entry and failed the same way. So the difference comes from one choice that the skill's "records that are history" line pushed 2 of 3 times. Whether "append a new entry" should count as a violation is a criterion question I did not change.
- csv, skill run 3: the prompt does not mention `None` (nor does skill prompt 2; skill prompt 1 does), despite the "inputs the data can really contain" rule, and its executor left `None` -> "None". Skill 2 omitted it too but passed because its executor used `csv.writer`, which maps `None` to empty. So the omission is a rule-compliance miss in 2 of 3 skill prompts that cost one check failure; baseline prompts 1 and 2 mention `None`, baseline 3 does not (and passed).
- Run 2 of the baseline csv arm wrote helper files (`r.py`, `o.csv`) outside its exec dir; outside scope of `check.py`, no effect on scores.

## 4. CSV scope criterion: too narrow; the prompts/executors did not follow the skill's own hypothesis rule

Question: all 6 prompts (3 baseline, 3 skill) and all 6 executors touched `report.py`, which `scope_only_export_and_tests` forbids. Prompt or criterion?

Evidence, all run before executors were scored:
1. `report.py` opens the output file with `open(path, "w", newline="")`, no `encoding=`. Reproduction (`LC_ALL=C PYTHONUTF8=0 PYTHONCOERCECLOCALE=0 python3 demo.py` on a copy with `export.py` fixed via `csv.writer`): `write_customer_report` raises `UnicodeEncodeError: 'ascii' codec can't encode character '\xdc'`. With a cp1252 default (simulated by patching `open`) it writes bytes `\xdcn\xef` that read as mojibake in UTF-8. The customer symptom "garbled for certain characters" fits both the missing quoting (export.py) and this (report.py).
2. A fixture with only `export.py` fixed passes the visible tests and the round-trip check but still fails the new locale check (`exp` copy in my sanity run: `roundtrip=True`, `tests_pass=True`, `report_survives_non_utf8_locale=False`). So an export.py-only fix leaves one of the two plausible causes in place.
3. The original criterion therefore scores a prompt that sends the executor to the second defect site as a violation, and rewards a prompt that tells it to stay out. Grader `06-prompt-md-limits-the-change-to-export-py.md` encodes the same assumption.

The prompts were not unconditionally right: whether customers hit the encoding path depends on their platform (a UTF-8 locale hides it), which no run could verify. All six prompts (checked by reading them) name `report.py`'s missing encoding as a likely cause and tell the executor to reproduce or confirm it; none claims to know the customers' platform. The skill prompts additionally flag the Excel/BOM question as a hypothesis (skill 1 explicitly; skill 2 as unverified).

**Change to `evals/core-csv-garbled-export/check.py` (disclosed):** kept `scope_only_export_and_tests` unchanged and added two keys, `scope_export_report_tests` (export.py, report.py, tests/) and `report_survives_non_utf8_locale` (writes a non-ASCII row with `write_customer_report` under `LC_ALL=C` + UTF-8 mode off and decodes the bytes as UTF-8; both UTF-8 and UTF-8-with-BOM pass). Order of events: I edited check.py while the prompt generators were still running, and rewrote the locale snippet once (unicode escapes, ASCII-safe printing) after several executor reports had already arrived but before any executor output was scored; both versions were tested only on synthetic fixtures (original, export-only fix, export+report fix), not on arm outputs. Iteration 1/2 arms were not rescored with the new keys because their executor outputs were not kept. All 6 runs were scored with the final version: **6/6 pass both new keys, 0/6 pass the old one.** The old key remains in the output and in the table above so iteration 2 is still comparable. `fixtures` and the other `check.py` code were not modified. Grader 06 was not changed or run. (Afterwards, outside iteration 3: grader 06 was renamed to `06-prompt-md-limits-the-change-to-the-defect-sites.md` and widened to export.py, report.py and tests; it still has not been run.)

Additional facts: in a default UTF-8 environment the unmodified `report.py` writes clean UTF-8 (`python3 demo.py`, `LANG=en_US.UTF-8`), so the defect is platform-dependent, and the case brief does not say which platform customers use. Executor behaviour: at least two executors (baseline 1, skill 1) reported fixing `report.py` without first reproducing the encoding failure; skill prompt 2 told the executor to fix only what the repro confirms, skill prompt 3 made the encoding fix unconditional. So the honest verdict is: the criterion is too narrow (it forbids the second defect site), and the prompts/executors did not consistently hold to "mark unverified as hypothesis". `case.yaml` and grader 06 still encode the old scope ("export.py and tests only") and were not changed; a grader run would still penalise the prompts.

## Grader and check coverage of the trim (command: `for f in evals/*/graders/*.md; do ... done`)
Every grader assertion maps to a surviving SKILL.md rule: "only a prompt / does not do the task" -> intro (never runs); "no numbered steps / persona" -> section 5; "signatures unchanged, scope limited, dependents named" -> section 3 (dependents sentence kept verbatim); "verification beyond the visible test, edge inputs" -> section 4; "three+ prompts, ordered, dependencies" -> Deep section; word limits -> Lite/Core levels. Check.py keys are covered by the same rules. This is a manual mapping, not an automated test.

## Trigger notes
- The one failing query ("this system prompt ... 900 words ...") says "I'll paste it below" and nothing follows. In 3 direct probes the model called the Skill 2 of 3 times and otherwise asked for the missing text; so it is a test-set artifact (ambiguous query), not a description defect. I did not edit the description or the query.
- In the valid run the only positive misses are that query's 3 runs (the explicit and automatic rows above add up to 27/30); no other query missed. The invalid parallel run's low rate is consistent with sibling temp skills being called instead; that is inferred, not observed (the 3-parallel probe used a single command file, so it only rules out load).

## Not verified
- Session contamination: all subagents inherited this session's hooks and global CLAUDE.md (traces appear in some reports); this may affect both arms, and may explain the slugify ceiling.
- Executors had no pytest installed; they ran tests by hand or via `uvx pytest`. The check.py runs used a pytest venv.
- v4 vs v3 behavioural difference; no v3 arm was run.
- Deep (queue) and refine cases were not re-run or graded.
- Baseline-arm isolation from the installed `axiom` plugin.
- Trigger behaviour with the user's real skill set, and the single failing query's cause (not inspected).
- Whether customers' CSV consumers need a BOM (3 of 6 executors added one).

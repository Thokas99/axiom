# Agent skills

A small collection of [Agent Skills](https://agentskills.io), each in `skills/<name>/SKILL.md`, installable with [`npx skills`](https://github.com/vercel-labs/skills) into Claude Code, Codex, Gemini CLI, Cursor and other agents.

| Skill | Use for | Evidence |
|---|---|---|
| [`axiom`](skills/axiom/SKILL.md) | Writing, tightening and splitting prompts for another agent (writes the prompt, never runs it) | [below](#axiom) |
| [`zensical`](skills/zensical/SKILL.md) | Setting up, theming, migrating (from MkDocs / Material for MkDocs) and publishing [Zensical](https://zensical.org) docs sites | [results](evals/zensical/results.md) |

## Install

```bash
npx skills add Thokas99/axiom --list                        # see what is available
npx skills add Thokas99/axiom                               # pick interactively
npx skills add Thokas99/axiom --skill '*' -g -y             # all skills, user-wide
npx skills add Thokas99/axiom --skill axiom -a claude-code  # one skill, one agent
```

Manual: copy `skills/<name>/` to `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex, Gemini CLI, Cursor). On Claude.ai, zip the skill folder and upload it as a custom skill.

## Adding a skill

Create `skills/<name>/SKILL.md` with `name` and `description` frontmatter (the folder name and `name` must match). Put its cases in `evals/<name>/` (axiom's predate this and sit directly under `evals/`). `npx skills` discovers it with no registration.

## axiom

An instruction-only skill that turns a request into a short, scoped, verifiable prompt for another agent. It writes, tightens and splits prompts. It never runs them: the user asked for a prompt, and doing the task hides it. One file, no scripts (v4, 753 words).

### What it does

| Level | Use for | Output |
|---|---|---|
| **Lite** | Mechanical, well-bounded change (rename, config edit) | 2-5 sentences, under ~100 words |
| **Core** (default) | Typical bug fix or feature | One prompt, ~80-200 words |
| **Deep** | Multi-stage work (migration, rewrite) | Ordered short prompts, each verifiable; open questions first |

The name is a checklist, asked as questions and not printed as a template: **A**im, e**X**isting context, **I**nvariants, **O**utcomes, **M**easurement.

Rules that shape the output:

- Read the repo first; put verified facts in the prompt and mark guesses as hypotheses, not tasks.
- Name what must not break, and state scope as what the agent *may* touch. If the fix affects a dependent (e.g. stored keys), put the minimal change to preserve it in scope.
- Give a check the agent can run, and list the inputs the data can really contain (empty, `None`, non-ASCII, repeated separators).
- Say what, not how: no step lists, personas or "think step by step".
- Reply with the prompt in a fenced block plus at most three lines (level, assumptions, open questions).

### Evidence

Cases live in `evals/<case>/` (`prompt.md`, `files/`, `check.py`, `graders/`). Each is run without the skill (baseline) and with it; executable cases are scored by running the generated prompt on a small repo and checking the result with `check.py`.

| Iteration | What was measured | Result |
|---|---|---|
| 1 | Blind-graded assertions, 5 cases, 1 run | 41/44 vs 34/44 baseline; prompts shorter on 3 of 4 compared |
| 2 | Added held-out slugify case; scope fix | [results](evals/results-iteration-2/results.md) |
| 3 | Trigger test; 3 runs per arm on 3 cases | [results](evals/results-iteration-3/results.md) |

Iteration 3 in numbers:

| Case | Baseline | Skill |
|---|---|---|
| rename | 0/3 | 2/3 |
| csv (excluding the old scope check) | 3/3 | 2/3 |
| slugify | 3/3 | 3/3 |

- Not significant at n=3 (rename: Fisher p = 0.40). Skill prompts were 25-67% shorter.
- Trigger (`run_eval.py`, 3 runs per query): 27/30 positive runs, 0/30 on near-miss negatives.
- The CSV scope criterion was found too narrow (the defect has a second site in `report.py`); a new check was added and the original kept. Details and the disclosure are in the iteration-3 results.

### Limitations

- Three cases, three runs per arm; too few for significance. Deep and refine cases were not re-run, and Deep prompts were graded as text only.
- Checker criteria were changed after seeing results (iterations 2 and 3); both are disclosed in the results files.
- Trigger was measured with only the project-level skill loaded, using one worker per project root. The default harness gives invalid numbers because other installed skills and sibling copies interfere.
- Subagents inherited the author's session hooks and global instructions, which may affect both arms.
- v4 was not compared against v3.

### Re-running

```bash
# downstream check for one case
python evals/<case>/check.py <repo_copy> <original_files_dir>

# score a set of runs (iteration 3 layout: <runs>/<case>/<arm>/<n>/exec)
python evals/results-iteration-3/score_runs.py <runs_dir> evals

# plugin eval
cp -r evals skills/axiom/ && claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

The checks need `pytest`. For the trigger test, use skill-creator's `scripts/run_eval.py` with `evals/trigger/trigger-eval.json`, one process per project root.

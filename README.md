# AXIOM

An instruction-only [Agent Skill](https://agentskills.io) that turns a request into a short, scoped, verifiable prompt for another agent. It writes, tightens and splits prompts; it never runs them.

Levels: **Lite**, **Core** (default), **Deep**. Principles: **A**im, e**X**isting context, **I**nvariants, **O**utcomes, **M**easurement, asked as questions, not a template.

## Install

```bash
npx skills add Thokas99/axiom --skill axiom -a claude-code      # one agent
npx skills add Thokas99/axiom --skill axiom -g -y                # user-wide
```

Manual: copy `skills/axiom/` to `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex, Gemini CLI, Cursor). On Claude.ai, zip the `axiom/` folder and upload it as a custom skill.

## Evaluation

Five cases in `evals/`, each run without the skill (baseline) and with it. Executable cases were scored by running the generated prompt on a small repo and checking the result with `evals/<case>/check.py`.

| | Baseline | AXIOM v1 |
|---|---|---|
| Assertions passed (blind-graded, iteration 1) | 34/44 | 41/44 |
| Prompt words (rename / csv / queue / refine) | 238 / 515 / 1805 / 84 | 92 / 242 / 1182 / 101 |

Iteration 2 (current v3) added a held-out case and fixed a scope regression; see `evals/results-iteration-2/results.md`. Rename and slugify pass every downstream check; the CSV case still fails its scope check.

## Limitations

- Five cases, one run each; variance is unmeasured.
- Two checker criteria were changed after seeing early results (disclosed in the results file).
- Deep prompts were graded as text only, never executed.
- Trigger behaviour was only simulated (the `claude -p` harness could not run), and not re-tested for v3.
- `SKILL.md` is about 830 words, not minimised further.

## Re-running

Copy `evals/` into `skills/axiom/` and run `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold`. Downstream check: `python evals/<case>/check.py <repo_copy> <original_files_dir>`.

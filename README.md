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

Iteration 2 added a held-out case and fixed a scope regression (`evals/results-iteration-2/results.md`). Iteration 3 (current v4, 753 words) trimmed the skill, ran the trigger test and repeated three cases 3x per arm; see `evals/results-iteration-3/results.md`. At n=3 the pass-rate differences are not significant; prompts were 25-67% shorter.

## Limitations

- Three cases, three runs per arm (iteration 3); too few for significance. Deep and refine cases were not re-run.
- Checker criteria were changed after seeing results in iteration 2 and (CSV scope, added keys) in iteration 3; both disclosed in the results files.
- Deep prompts were graded as text only, never executed.
- Trigger measured with `run_eval.py` (27/30 positive runs, 0/30 negative) only with project-level skills loaded; needs one worker per project root to be valid (see results).
- `SKILL.md` is 753 words; v4 vs v3 behaviour not compared.

## Re-running

Copy `evals/` into `skills/axiom/` and run `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold`. Downstream check: `python evals/<case>/check.py <repo_copy> <original_files_dir>`.

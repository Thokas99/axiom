# AXIOM: adaptive prompt engineering skill

AXIOM turns a request into a concise, context-aware, scope-controlled prompt for another agent. It writes, tightens and decomposes prompts and never executes them. Levels: Lite, Core (default), Deep. The skill is a single instruction-only `SKILL.md` following the Agent Skills format (`name`, `description`, Markdown body; no scripts, no dependencies).

Principles: **A**im, e**X**isting context, **I**nvariants, **O**utcomes, **M**easurement. They are questions the prompt must answer, not a template to fill in.

## Install

This repo follows the layout the `skills` CLI (`npx skills`) discovers: the skill lives in `skills/axiom/SKILL.md`, and `evals/` sits outside it so installs stay minimal (the installed skill is that one file).

After you push this repo to a git host (I have not published or installed anything), install per harness, project-level by default:

```bash
npx skills add <owner>/axiom                         # pick agents interactively
npx skills add <owner>/axiom --skill axiom -a claude-code
npx skills add <owner>/axiom --skill axiom -a codex -a gemini-cli -a cursor
npx skills add <owner>/axiom --skill axiom -g -a claude-code -y   # user-wide, non-interactive
npx skills remove axiom                              # uninstall
npx skills update                                    # pull newer versions
```

Add `--copy` to copy files instead of symlinking. Try it from a local clone first with `npx skills add ./axiom` (no `<owner>` needed).

Verified locally (CLI run in a throwaway project, copy mode): `npx skills add <this repo> --skill axiom -a claude-code -a codex -a gemini-cli -a cursor` placed byte-identical copies in `./.claude/skills/axiom/` (Claude Code) and `./.agents/skills/axiom/` (shared by Codex, Gemini CLI and Cursor). Other agents the CLI supports follow its own path table; I did not test those. Skill triggering inside each client was not tested.

Manual fallback, no CLI: copy `skills/axiom/` to `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex, Gemini CLI and others); on Claude.ai zip the `axiom/` folder and upload it as a custom skill.

## What was evaluated

Four cases (`evals/`): rename (Lite, executed downstream), garbled CSV export (Core, executed downstream), job-queue migration (Deep, prompt only), refine a bloated prompt (prompt only). Each was run without the skill first (baseline), then with it. Prompt quality was graded by a blind grader agent (labels shuffled) on 44 assertions; for the two executable cases, a fresh agent then carried out each generated prompt on a copy of a small repo and scripted checks (`evals/*/check.py`) scored the result.

| | Baseline | With AXIOM |
|---|---|---|
| Assertions passed | 34/44 (78%) | 41/44 (93%) |
| Prompt length, words (rename / csv / queue / refine) | 238 / 515 / 1805 / 84 | 92 / 242 / 1182 / 101 |
| Rename downstream | rewrote CHANGELOG history, scope check failed | all 5 checks passed |
| CSV downstream | scope check failed (touched report.py) | scope check failed; also missed None-as-empty |

Reading: the clearest gains are shorter prompts, protected history and decoys, and no step-by-step micromanagement. The CSV case shows no downstream gain. Token and time cost were about equal (~105k vs ~104k tokens per case including executors).

Trigger behaviour (explicit, automatic, inappropriate): see limitations; the real harness could not run here, so a skill-selection simulation was used instead (20 realistic queries, 10 should trigger incl. 3 explicit, 10 should not incl. near-misses, 2 shuffled passes, against a 12-skill catalog): 20/20 correct selections and 0 false activations.

## Limitations

- Small: 4 cases, one run each, so run-to-run variance is unmeasured. Treat the +15 point gap as indicative, not established.
- CSV case: AXIOM's prompt still let the agent edit `report.py` and did not name `None` handling, so the executed result was no better than baseline. Whether `report.py` is out of scope is a judgement; the criterion was fixed before the runs and kept.
- Deep prompts were graded as text only; no decomposed prompt was executed.
- Prompt-quality assertions are LLM-graded; the grader saw no labels, but it is still a model's judgement.
- Generator agents could read the repo; in a plain chat with no files, AXIOM will rely on what the user pastes and will flag assumptions instead.
- Trigger testing: `claude -p` is not signed in inside this sandbox, so the standard trigger harness and description-optimisation loop did not run (their output was discarded as meaningless). The simulation measures description selection only, with easy-ish negatives, not real activation in a live client. Real `/axiom` slash invocation was not tested.
- The Lite target ("about 80 words") was overshot by the rename prompt (92). SKILL.md is ~750 words and has not been minimised further.
- Results are specific to the model used for the runs.

## Re-running the evals

Trigger-test inputs and simulation answers are in `evals/trigger/` (the real harness could not run here; see limitations). Cases follow the skill-creator layout (`evals/<case>/prompt.md`, `case.yaml`, `graders/`, `files/`). The CLI expects them next to the skill, so to run them with Claude Code v2.1.269+ (billed runs) copy `evals/` into `skills/axiom/` first, then `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold` from there. Downstream checks: `python evals/<case>/check.py <repo_copy> <original_files_dir>`.

---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I've got a Material for MkDocs site for our lab's Python package. mkdocs.yml has plugins: search, blog, gen-files (generates API pages), mkdocstrings, awesome-pages, and `hooks: [hooks/shortcodes.py]`. We deploy with `mkdocs gh-deploy`. I want to move to Zensical. What breaks, and what's the step-by-step plan? Write it to migration-plan.md

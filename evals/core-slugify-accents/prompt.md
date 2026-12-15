---
tags: [axiom]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

our blog urls look broken for titles with accents or punctuation, like "Crème Brûlée & Co." ends up with weird characters in the link. can you write the prompt i should give a coding agent to fix it? repo is in the working dir.

Input files: slug.py, tags.py, posts.py, tests/test_slug.py

---
tags: [axiom]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

customers keep telling us the CSV export comes out garbled when their names or notes have certain characters. i need to hand this to a coding agent to fix. can you write the prompt? repo is in the working dir.

Input files: export.py, report.py, tests/test_export.py

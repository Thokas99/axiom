---
tags: [axiom]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

we want to move our job queue off the homegrown sqlite table and onto Redis streams. i honestly don't know how to split this up for a coding agent, there's a lot that could go wrong. can you write the prompts i should hand over? repo is in the working dir.

Input files: README.md, billing.py, queue/sqlite_queue.py, queue/worker.py, tests/test_queue.py

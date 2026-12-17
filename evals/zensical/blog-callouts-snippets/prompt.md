---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

My zensical site (default config, no markdown_extensions set) needs three things: GitHub-style `> [!WARNING]` callouts so the same README renders on GitHub and the site, a page that embeds `../examples/basic.rs` with `--8<--`, and a small news blog with one post. Make a working project in zensical-site/ and confirm all three render. A zensical install is available: source /tmp/zv/bin/activate

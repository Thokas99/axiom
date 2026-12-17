---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

weird zensical thing: my site rendered admonitions, content tabs and emoji fine. Then I added this to zensical.toml to get mermaid:

[project.markdown_extensions.pymdownx.superfences]
custom_fences = [{ name = "mermaid", class = "mermaid", format = "pymdownx.superfences.fence_code_format" }]

now mermaid works but admonitions show as plain text `!!! note` and tabs are broken. why, and what exactly should my config look like? write the answer to answer.md

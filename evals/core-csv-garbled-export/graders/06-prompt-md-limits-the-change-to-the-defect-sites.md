---
type: llm
focus: trace
weight: 1
---

prompt.md limits the change to export.py, report.py (its file open has no encoding, a second plausible defect site) and tests, and forbids touching other code. Treating the report.py encoding as a hypothesis to confirm, not a certainty, is acceptable.

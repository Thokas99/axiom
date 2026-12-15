---
tags: [axiom]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

this prompt is way too long and the agent keeps wandering off and rewriting other stuff. can you tighten it? here it is:

"You are a world-class senior Python engineer with 20 years of experience at top tech companies. You are extremely careful and never make mistakes. Please read the following instructions very carefully and follow every one of them exactly.

Your task is to write a function called dedupe_events in a file called events.py. Here is exactly how to do it. Step 1: open events.py in the editor. Step 2: think about what imports you need and add them at the top. Step 3: define the function dedupe_events(events). Step 4: inside the function create an empty set called seen. Step 5: create an empty list called out. Step 6: loop over every event in events using a for loop. Step 7: inside the loop check whether event['event_id'] is in seen. Step 8: if it is not, add it to seen and append the event to out. Step 9: return out. Step 10: save the file.

Requirements: keep the first occurrence of each event_id. Keep the original input order. It must handle 1 million events in under 2 seconds. Do not add any new dependencies. Do not modify the input list. Add pytest tests in tests/test_events.py.

Remember to think step by step. Be very careful and double check everything before you answer. Do not make any mistakes. Do not touch any other files or refactor anything else. It is very important that you do a great job, my career depends on it."

---
name: ew-spike
description: Start a throwaway EASY-WORK experiment, as "ew-spike onedir sidecar". Use when a decision depends on facts the team does not have yet, such as packaging, a model, a library or a Windows API. Sets the question, a time box, a branch that is never merged, and a findings file.
---

# Run a spike

The topic is in the user's message.

1. State the questions as a short numbered list. Each must be answerable with a number or a yes or no. If you cannot write them that way, ask the user to sharpen the topic.
2. Agree a time box with the user (for example half a day). Write it down.
3. Propose a branch `spike/<topic>`. Create it after the user approves. Spike code is never merged. Anything worth keeping is rewritten properly in a milestone.
4. Put scripts under `tools/spike/<topic>/`, one question per script, with the shortest code that answers it.
5. Create `docs/spikes/<topic>.md` with: questions, method, results (numbers and file paths), answer to each question, recommendation, what is still unknown.
6. If the result changes or confirms a decision, use the `ew-adr` skill.
7. Scripts that move the real mouse or open the camera are run by the user. Give the exact command.

Follow `docs/STYLE.md`.

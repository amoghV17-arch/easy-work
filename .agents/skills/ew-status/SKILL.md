---
name: ew-status
description: Show where the EASY-WORK project stands, as "ew-status". Use at the start of a session or when the user asks what to do next. Reads progress, gates, decisions and learning state, and answers in a few lines.
---

# Project status

1. Read `docs/PROGRESS.md` and the roadmap in `docs/MASTER-PLAN.md` (section 15).
2. Run `just learn-due` to count cards due for review, and `git status` and `git branch --show-current`.
3. Reply in a short paragraph and a few lines, no tables:
   - Current milestone and what is left in it.
   - Gate status for G0, G1 and G2, with the last measured number for any open gate.
   - ADRs still proposed.
   - Learning cards due.
   - The single next action.
4. If `docs/PROGRESS.md` disagrees with the code or the benchmark files, say so and ask which is right.

Follow `docs/STYLE.md`.

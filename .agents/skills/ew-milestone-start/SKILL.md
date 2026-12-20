---
name: ew-milestone-start
description: Begin an EASY-WORK milestone. Use when the user says "start M3", "ew-milestone-start M3" or begins any milestone M0 to M15. Checks gates, prints the brief and concept list, creates the learning log skeleton, drafts a task plan, then stops for approval before any code.
---

# Start a milestone

The milestone id (M0 to M15) is in the user's message. If it is missing or unclear, ask once.

1. Read `AGENTS.md`, `docs/PROGRESS.md`, and in `docs/MASTER-PLAN.md`: the roadmap row (section 15.1), the milestone detail (15.3), the starting prompt (section 22) and the concept list (23.4).
2. Preflight. Stop and say why if any of these fail:
   - The previous milestone is marked done in `docs/PROGRESS.md`.
   - M2 and later need gate G0 passed. M4 and later need gate G1 passed. M8 and later need gate G2 passed.
   - `git status` shows no uncommitted work that would mix into this milestone. If it does, tell the user and ask how to proceed.
3. Create the learning log skeleton. Run, with the real values:
   `just learn-new M<nn> <slug> "<title>" "<comma separated concepts>"`
   For example: `just learn-new M03 air-mouse "Air mouse" "One Euro filter,Hysteresis,SendInput"`.
   The concepts come from section 23.4 for this milestone. The cards start as placeholders marked `status: todo`.
4. Print a short brief for the user:
   - Goal in one or two sentences.
   - Deliverables and acceptance checks, copied from the plan.
   - The concepts they will meet.
   - The risks that matter for this milestone.
   - Which steps only the user can run (anything using the camera or moving the real mouse), with the exact command.
5. Draft a task plan of 3 to 10 tasks. For each task: what changes, which files, which test proves it.
6. Propose a branch name `m<n>-<slug>`. Create it only after the user approves.
7. Stop. Do not write code. Tell the user to reply with approval or changes, and say that the milestone prompt in section 22 is what to use next.

Write all prose following `docs/STYLE.md`.

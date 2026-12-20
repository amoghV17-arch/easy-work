---
name: ew-milestone-test
description: Run the EASY-WORK checks and report pass or fail against the current milestone's acceptance list. Use before finishing a milestone, after a risky change, or when the user asks "does it pass". Never claims a pass it did not run.
---

# Test a milestone

1. Find the current milestone in `docs/PROGRESS.md` and its acceptance list in `docs/MASTER-PLAN.md` (sections 15.3, 15.2 for gates, and the prompt in section 22).
2. Run `just check` (lint, type check, unit, replay, integration tests). If a recipe does not exist yet for this milestone, say so and run what does exist.
3. Run `just learn-check`. Cards still marked todo are fine here and are reported as a count.
4. For every acceptance item, decide how it is proven:
   - Automated: run it and record the result.
   - Needs the user: it opens the camera, moves the real mouse, or needs a person. Do not run it. List the exact command and what number to report back.
   - Manual review: say what the user should look at.
5. Output one table with columns Check, Result (pass, fail, needs you), Evidence. Evidence is a number, a test name or a file path. No result without evidence.
6. If something failed, show the first failure in full and propose the smallest fix. Do not fix anything outside the milestone.

Never run gesture mode, the lab, injection tests, or live benchmarks. Never mark a gate item as passed without the measured number.

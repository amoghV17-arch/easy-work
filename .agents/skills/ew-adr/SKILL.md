---
name: ew-adr
description: Create an architecture decision record for EASY-WORK, as "ew-adr use stdio instead of websocket". Use whenever a real technical decision is made or an earlier one changes. Writes a short numbered file in docs/adr/ with context, options, decision, consequences and revisit triggers.
---

# Record a decision

1. Find the next number: list `docs/adr/` and take the highest four-digit prefix plus one.
2. Copy `docs/adr/0000-template.md` to `docs/adr/<number>-<kebab-title>.md`.
3. Fill every section from what actually happened in the conversation and the code:
   - Status: proposed, accepted, or superseded by <number>.
   - Context: the problem and the constraints in a short paragraph.
   - Options considered: two to four, each with one line for and one against.
   - Decision: what was chosen and one sentence on why.
   - Consequences: what gets easier, what gets harder, what to watch.
   - Revisit when: the concrete trigger that should reopen it (a measured number, a failure, a new fact).
   - Evidence: links to benchmark files or sources.
4. If this replaces an earlier ADR, set that one's status to superseded and link both ways.
5. Add the ADR to the list in `docs/PROGRESS.md`.

Keep it under one page. Do not record decisions that were not made. Follow `docs/STYLE.md`.

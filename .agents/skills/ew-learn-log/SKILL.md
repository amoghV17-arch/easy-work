---
name: ew-learn-log
description: Fill or rebuild all learning cards for an EASY-WORK milestone, as "ew-learn-log M3". Use at the end of a milestone or when cards are missing. Finds concepts from the plan's list and from what the milestone actually added, then writes verified beginner-level cards.
---

# Write the milestone's learning log

The milestone id is in the user's message. Default to the current milestone in `docs/PROGRESS.md`.

1. Open the milestone's log in `docs/learning/`. If it does not exist, create it with `just learn-new M<nn> <slug> "<title>" "<concepts>"`.
2. Collect concepts from three places:
   - The concept list for this milestone in section 23.4 of `docs/MASTER-PLAN.md`.
   - New dependencies since the milestone began: changes in `engine/pyproject.toml`, `apps/desktop/package.json` and `apps/desktop/src-tauri/Cargo.toml` (use `git diff` against the milestone branch point).
   - New modules, protocols, Windows APIs and patterns visible in the diff.
   Remove duplicates. Skip trivia.
3. For each concept, write or finish a card as described in the `ew-learn` skill: what it is, what it does here, how it works, why chosen, a path, two or three basic questions, an official source.
4. Verify claims against official documentation. Mark anything you cannot verify as "unverified" and list those at the end of your reply.
5. Replace every `status: todo` placeholder or delete the placeholder if the concept turned out not to be used.
6. Run `just learn-check-strict` and `just learn-index`. Fix what they report.
7. Reply with the list of card titles and how many are unverified. Do not paste the cards.

Basic level only. If a card starts needing more than a short paragraph per section, the concept is too big: split it into two cards.

Follow `docs/STYLE.md`.

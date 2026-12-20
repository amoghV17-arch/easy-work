---
name: ew-milestone-done
description: Finish an EASY-WORK milestone. Use when the user says the milestone is complete, as "ew-milestone-done M3". Verifies acceptance and gates, updates progress, writes ADRs and learning cards, rebuilds the glossary, and proposes a commit. Commits only when told to.
---

# Finish a milestone

The milestone id is in the user's message.

1. Run the `ew-milestone-test` steps. Do not continue past a failing check.
2. Gates.
   - M1 finishing means gate G0 is being judged: confirm every item in section 15.2 has a file in `docs/benchmarks/`. Present the evidence. The user decides.
   - M3 finishing means gate G1: every row of the G1 table needs a measured number in `docs/benchmarks/`. If any row is missing or failing, the milestone is not done. Say which rows.
   - M7 finishing means gate G2, same rule.
3. Decisions. List every decision made during the milestone that is not already recorded. For each, create an ADR with the `ew-adr` skill. If ADR 0001 should change status (accepted, superseded), propose that.
4. Learning. Run the `ew-learn-log` skill for this milestone. Then run `just learn-check-strict` and `just learn-index`. Fix anything they report.
5. Progress. Update `docs/PROGRESS.md`: milestone status, date, gate results, links to benchmark files and ADRs, number of learning cards.
6. Propose a commit message in the form `m<n>: <summary>` and list the files that would be included. Commit only if the user has said to. Never push.
7. Tell the user the next milestone and any gate that now unlocks. Keep it to a few lines.

Write all prose following `docs/STYLE.md`.

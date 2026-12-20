# Progress

Updated by the `ew-milestone-done` skill. The plan is `MASTER-PLAN.md`. Gates are defined in its section 15.2.

## Current focus

Milestone: M0 Bootstrap (done). M1 Technical spike is next.

## Milestones

| Id | Name | Status | Finished | Notes |
|---|---|---|---|---|
| M0 | Bootstrap | done | 2026-12-20 | Local checks and desktop launch pass. [Windows CI passed](https://github.com/amoghV17-arch/easy-work/actions/runs/50644030566). |
| M1 | Technical spike | not started | | Gate G0 is judged here |
| M2 | Engine core | not started | | |
| M3 | Air mouse | not started | | Gate G1 is judged here |
| M4 | Gesture engine and actions | not started | | Needs G1 |
| M5 | Desktop shell | not started | | Needs G1 |
| M6 | Persistence and bindings | not started | | |
| M7 | Packaging and public beta | not started | | Gate G2, release v0.1.0 |
| M8 | App profiles | not started | | v0.2 |
| M9 | Custom gesture builder | not started | | v0.3 |
| M10 | Voice | not started | | v0.4 |
| M11 | Combos and radial menu | not started | | v0.5 |
| M12 | Adaptive control | optional | | |
| M13 | Intent layer | optional | | |
| M14 | Alternative sensors spike | optional | | |
| M15 | Android | separate track | | |

Status values: not started, in progress, done, optional, separate track.

## Gates

| Gate | Meaning | Result | Evidence |
|---|---|---|---|
| G0 | Stack freeze after M1 | open | |
| G1 | Air mouse reliability after M3 | open | |
| G2 | Release readiness after M7 | open | |

## Decisions

| ADR | Title | Status |
|---|---|---|
| 0001 | Stack and process model | proposed |
| 0002 | TypeScript compatibility | accepted |

## Learning

Cards written: 19. Run `just learn-due` for cards to review.

## Open questions for the owner

- Laptop CPU, RAM, Windows version and camera model (needed for M1).
- Open source, open core or closed (decide by M7).
- Who can test G0 and G1.

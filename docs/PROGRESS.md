# Progress

Updated by the `ew-milestone-done` skill. The plan is `MASTER-PLAN.md`. Gates are defined in its section 15.2.

## Current focus

Milestone: M2 Engine core (done). M3 Air mouse is next.

## Milestones

| Id | Name | Status | Finished | Notes |
|---|---|---|---|---|
| M0 | Bootstrap | done | 2026-12-20 | Local checks and desktop launch pass. [Windows CI passed](https://github.com/amoghV17-arch/easy-work/actions/runs/50644030566). |
| M1 | Technical spike | done | 2026-12-21 | G0 passed with the deferrals in ADR 0003. See `docs/spikes/m1.md`. |
| M2 | Engine core | done | 2026-12-22 | Live tracking, cursor and lifecycle checks completed. See the [live run](benchmarks/2026-12-22-m2-live-camera.md) and [engine build](benchmarks/2026-12-22-m2-engine-build.md). |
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
| G0 | Stack freeze after M1 | passed with deferrals | [M1 review](spikes/m1-g0-review.md), [ADR 0003](adr/0003-defer-g0-evidence.md) |
| G1 | Air mouse reliability after M3 | open | |
| G2 | Release readiness after M7 | open | |

## Decisions

| ADR | Title | Status |
|---|---|---|
| 0001 | Stack and process model | accepted |
| 0002 | TypeScript compatibility | accepted |
| 0003 | Defer two G0 evidence items | accepted |
| 0004 | M2 camera and action defaults | accepted |

## Learning

Cards written: 19 for M0, 18 for M1 and 13 for M2. Run `just learn-due` for cards to review.

## Open questions for the owner

- How to distribute and monetize the MIT-licensed project (decide by M7).
- Who can test G1.

# EASY-WORK: rules for the coding agent

EASY-WORK is a local-first Windows interaction layer. A webcam hand tracker drives an air mouse and gestures, a microphone adds voice later, and per-app bindings map triggers to safe actions. It is a solo project built in milestones. The full plan is `docs/MASTER-PLAN.md`. Current state is `docs/PROGRESS.md`.

## Two rules above all

1. The air mouse is the core. Cursor movement, clicking and dragging must be reliable before anything else is built. No work after milestone M3 starts until gate G1 has passed (plan section 15.2).
2. The product is an interaction layer, not a gesture mouse. Sources produce signals, recognizers produce triggers, bindings in a context run registry actions. The pointer has its own fast path and does not go through bindings.

## Always

- Read the plan sections named in the milestone prompt before writing code.
- Work in small steps, each with a test.
- Stop and ask before adding a dependency (give package, version, license, reason), changing a contract in `contracts/`, or touching anything outside the current milestone.
- Check versions, APIs and licenses against the official documentation. Do not rely on memory. If you cannot check, say so.
- Record every real decision with the `ew-adr` skill.
- Measure before optimizing. Numbers go in `docs/benchmarks/`.

## Never

- Start gesture mode, the lab, injection tests, or anything that opens the camera or moves the real mouse. Tell the user the exact command and ask them to run it.
- Write camera frames or audio to disk. Add network calls to the engine. Execute shell strings built from data.
- Log or print at info level or above inside the pointer hot path, or touch the database there.
- Commit unless the user asks. Never push.
- Invent APIs, flags or version numbers.

## Stack (proposed until gate G0, see docs/adr/0001)

Python 3.12 engine (`engine/`, package `easywork`), Tauri 2 shell in Rust, React with TypeScript UI (`apps/desktop/`), MediaPipe Hand Landmarker, SQLite, JSON lines over stdio between shell and engine, contracts generated from Pydantic models into `contracts/`.

## Layout

- `engine/src/easywork/`: core, capture, tracking, features, pointer, recognition, bindings, actions, workflows, platform, storage, voice, ipc, app
- `apps/desktop/`: React UI in `src/`, Tauri in `src-tauri/`
- `docs/`: plan, progress, ADRs, benchmarks, learning log
- `tools/`: doctor, fetch_models, learn, bench, replay, gen_contracts
- `.agents/skills/ew-*`: the workflow skills

## Commands

Run `just` to list recipes. The ones you will use most: `just doctor`, `just check`, `just test`, `just schema`, `just learn-check`, `just learn-index`. Recipes for code that does not exist yet fail until their milestone lands.

## Workflow

Every milestone follows `ew-milestone-start`, build, `ew-milestone-test`, `ew-milestone-done`. Use `ew-learn <term>` when a new concept appears. `ew-milestone-done` writes the learning cards. The user approves the plan before code and decides whether a gate passed.

## Style for any prose you write

Follow `docs/STYLE.md`. Plain sentences, sentence-case headings, no em dashes, no stock phrases. This applies to docs, learning cards, README text and release notes.

## Code conventions

- Python: typed, `ruff` and `pyright` clean, dataclasses for hot-path values, Pydantic at process boundaries.
- TypeScript: strict mode, generated protocol types only, no `any` at the boundary.
- Rust: keep the shell small. If logic can live in the engine or the UI, put it there.
- Tests next to the risk: replay fixtures for the pointer and recognizers, contract tests for the protocol.

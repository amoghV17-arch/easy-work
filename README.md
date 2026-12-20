# EASY-WORK project kit

A starter repo for EASY-WORK: a local-first Windows interaction layer that turns a webcam (and later a microphone and other sensors) into an air mouse, gestures and per-app actions. The air mouse is the core, and nothing else gets built until it is reliable.

The repository contains the project plan, workflow skills, a task runner, and the initial engine and desktop skeletons. The air mouse is not implemented yet.

## What is in it

| Path | What it is |
|---|---|
| `docs/MASTER-PLAN.md` | The whole plan: analysis, stack, architecture, schema, contracts, roadmap, milestone prompts, learning workflow |
| `AGENTS.md` | Short rules that Antigravity and Codex read on every turn |
| `.agents/skills/ew-*` | Ten workflow skills (start, test and finish a milestone, learn, quiz, ADR, benchmark, spike, status) |
| `justfile` | Task runner recipes |
| `tools/` | `doctor.py`, `fetch_models.py`, `learn.py` |
| `docs/PROGRESS.md` | Milestone and gate tracker |
| `docs/STYLE.md` | Writing rules for docs and learning cards |
| `docs/adr/` | Decision records (0001 is the stack, proposed) |
| `docs/benchmarks/` | Benchmark template and results |
| `docs/learning/` | Learning log, generated glossary |

## Start

1. Install the tools listed by `just doctor`, including the Microsoft C++ Build Tools and WebView2 required by Tauri on Windows.
2. Run `uv sync --project engine` and `pnpm --dir apps/desktop install`.
3. Run `just check` for the local checks. Run `just dev` to open the desktop skeleton.
4. Read `docs/PROGRESS.md` before starting the next milestone and follow the milestone workflow in the plan.

## Two things to know

- The agent must not start the camera or anything that moves your real mouse. Commands that do are marked in the `justfile`. You run them.
- Every number in the plan is a target until the M1 spike measures it on your machine.

The tools' file conventions were checked against their official documentation on 2026-12-17: Antigravity and Codex both read `AGENTS.md` and both load skills from `.agents/skills/<name>/SKILL.md`. If your version behaves differently, the skill files are plain Markdown you can paste into a message.

# EASY-WORK project kit

A starter repo for EASY-WORK: a local-first Windows interaction layer that turns a webcam (and later a microphone and other sensors) into an air mouse, gestures and per-app actions. The air mouse is the core, and nothing else gets built until it is reliable.

This kit contains the plan, the rules for your coding agent, a set of workflow skills, a task runner, and a learning log that grows with the build. It has no application code yet. Milestone M0 creates that.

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

1. Make a new folder, run `git init`, copy this kit into it, and open it as the workspace in Antigravity or Codex.
2. Install `just` (`winget install --id Casey.Just --exact`), then run `just doctor` and install whatever it lists as missing.
3. Open a fresh conversation and write: `Use the ew-milestone-start skill for M0.` In Antigravity you can type `/ew-milestone-start M0`.
4. Read the brief and the task plan, approve or change it, then paste the M0 prompt from section 22 of the plan.
5. Finish with `ew-milestone-test` and `ew-milestone-done M0`. Read the learning cards it writes.

## Two things to know

- The agent must not start the camera or anything that moves your real mouse. Commands that do are marked in the `justfile`. You run them.
- Every number in the plan is a target until the M1 spike measures it on your machine.

The tools' file conventions were checked against their official documentation on 2026-12-17: Antigravity and Codex both read `AGENTS.md` and both load skills from `.agents/skills/<name>/SKILL.md`. If your version behaves differently, the skill files are plain Markdown you can paste into a message.

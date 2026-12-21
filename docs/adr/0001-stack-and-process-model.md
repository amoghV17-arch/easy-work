# ADR 0001: Stack and process model

Status: accepted at G0, with the deferrals in ADR 0003
Date: 2026-12-17

## Context

EASY-WORK needs a webcam hand tracker that drives a very responsive air mouse, an interaction layer on top (triggers, bindings, actions), a polished desktop UI, local-only processing, and a path to a public Windows release. It is built by one person with an AI coding agent. The air mouse is the core, so the latency-critical path must stay simple and fast.

## Options considered

- Python engine with a Tauri and React shell, JSON lines over stdio. For: fastest iteration on the vision side, modern UI, no network port, small installer. Against: Python bundle size and startup, three languages, Tauri sidecar packaging is unproven for this project.
- Electron with a Python server. For: mature, a reference project used it. Against: large installer, higher idle memory.
- PySide6 in one process. For: one language, no IPC. Against: LGPL obligations, harder to reach a modern UI, UI work can disturb the hot path.
- Native Rust or C++ engine. For: best raw speed. Against: slow solo iteration, MediaPipe Windows build friction, no benefit until Python is proven too slow.

Details are in MASTER-PLAN sections 4 and 5.

## Decision

Python 3.12 engine with MediaPipe Hand Landmarker and a `ctypes` SendInput injector. Tauri 2 shell and React with TypeScript UI. Shell and engine talk over JSON lines on the engine's stdin and stdout. The pointer fast path runs inside the engine with no IPC. Voice runs in a separate worker process when it arrives. SQLite stores settings and bindings. The owner accepted this stack at G0 with the deferrals recorded in ADR 0003.

## Consequences

- Easier: iterating on tracking and pointer feel, record and replay tests, a UI that looks modern.
- Harder: packaging (PyInstaller plus Tauri sidecar), keeping contracts in sync across Python, TypeScript and Rust, startup time of the engine.
- Watch: engine memory when idle, antivirus reactions to the packaged engine, camera behaviour in dim light.

## Revisit when

- M1 measures software latency p95 over 40 ms after the optimization ladder in section 9.5.
- The PyInstaller onedir sidecar cannot be made to install and upgrade cleanly.
- Rust shell work grows beyond a few hundred lines, which suggests Electron or PySide6 fits better.

## Evidence

M1 evidence is summarized in [the spike findings](../spikes/m1.md) and [G0 review](../spikes/m1-g0-review.md). The results show working capture and pointer movement, but performance varied and the clean-account installation remains unverified. The owner passed G0 and deferred that installation test and missing performance measurements in [ADR 0003](0003-defer-g0-evidence.md).

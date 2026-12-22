# EASY-WORK task runner. Install just first: winget install --id Casey.Just --exact
# Recipes for code that does not exist yet fail until their milestone lands.
# Each command sits on its own line so the file works in Windows PowerShell 5.1 (no && there).

set windows-shell := ["powershell.exe", "-NoLogo", "-NoProfile", "-Command"]

py := if os() == "windows" { "py -3" } else { "python3" }

# list recipes
default:
    @just --list

# check that required tools are installed
doctor:
    {{py}} tools/doctor.py

# install engine and UI dependencies, then fetch model files
setup:
    uv sync --project engine
    pnpm --dir apps/desktop install
    {{py}} tools/fetch_models.py

# everything that must be green before a milestone ends
check: lint typecheck test schema-check

# all tests that are safe to run unattended
test: test-engine test-ui

test-engine:
    uv run --project engine pytest engine/tests -q -m "not injection"

test-ui:
    pnpm --dir apps/desktop test

# moves your real mouse inside a test window: run this yourself, not an agent
test-injection:
    uv run --project engine pytest engine/tests/injection -q -m injection

lint:
    uv run --project engine ruff check engine
    pnpm --dir apps/desktop lint
    cargo clippy --manifest-path apps/desktop/src-tauri/Cargo.toml -- -D warnings

fmt:
    uv run --project engine ruff format engine
    pnpm --dir apps/desktop format
    cargo fmt --manifest-path apps/desktop/src-tauri/Cargo.toml

typecheck:
    uv run --project engine pyright engine/src
    pnpm --dir apps/desktop typecheck

# run the engine on stdin and stdout for manual protocol testing
engine:
    uv run --project engine python -m easywork.app --stdio

# run the desktop app in development mode
dev:
    pnpm --dir apps/desktop tauri dev

# air mouse lab, console version until M5. Opens the camera and moves your real mouse: run it yourself
lab:
    uv run --project engine python -m easywork.pointer.lab

# record a landmark session (landmarks only, no video). Opens the camera: run it yourself
record name="session":
    uv run --project engine python -m easywork.tools.record {{name}}

# replay a recorded session through the pointer and recognizers
replay file:
    uv run --project engine python -m easywork.tools.replay {{file}}

# replay-based benchmarks, safe to run unattended
bench:
    uv run --project engine python tools/bench/replay_bench.py

# camera benchmarks. Opens the camera: run it yourself
bench-live:
    uv run --project engine python tools/bench/live_bench.py

# regenerate JSON Schema and TypeScript types from the engine models
schema:
    uv run --project engine python tools/gen_contracts.py

schema-check:
    uv run --project engine python tools/gen_contracts.py --check

build-engine:
    uv run --project engine pyinstaller engine/easywork.spec --noconfirm

build-app:
    pnpm --dir apps/desktop tauri build

# learning log tooling
learn-new id slug title="" concepts="":
    {{py}} tools/learn.py new {{id}} {{slug}} --title "{{title}}" --concepts "{{concepts}}"

learn-check:
    {{py}} tools/learn.py check

learn-check-strict:
    {{py}} tools/learn.py check --strict

learn-index:
    {{py}} tools/learn.py index

learn-due days="7":
    {{py}} tools/learn.py due --days {{days}}

learn-mark +ids:
    {{py}} tools/learn.py mark {{ids}}

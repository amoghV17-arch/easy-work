---
milestone: M00
title: Bootstrap
status: draft
created: 2026-12-20
---

# M00 learning log: Bootstrap

## Git and branches
id: git-and-branches
tags: bootstrap

What is it?
Git tracks changes; branches name separate lines of development.

What does it do in this project?
M0 uses a branch for the bootstrap work.

How does it work?
Commits record snapshots, and branches point to commits.

Why this and not something else?
Branches make it easier to review work before joining it to main.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Git and branches?
A: Git tracks changes; branches name separate lines of development.
Q: How does it help EASY-WORK?
A: M0 uses a branch for the bootstrap work.

Sources: https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell

## Monorepo
id: monorepo
tags: bootstrap

What is it?
A monorepo keeps multiple related projects in one repository.

What does it do in this project?
The engine, desktop app and shared documentation live together.

How does it work?
Each part has its own folder and configuration.

Why this and not something else?
One repository makes coordinated changes easier.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Monorepo?
A: A monorepo keeps multiple related projects in one repository.
Q: How does it help EASY-WORK?
A: The engine, desktop app and shared documentation live together.

Sources: https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories

## Python virtual environment
id: python-virtual-environment
tags: bootstrap

What is it?
A virtual environment isolates Python packages for a project.

What does it do in this project?
The engine has its own environment.

How does it work?
It stores a Python executable and installed packages in a local directory.

Why this and not something else?
Isolation avoids mixing project packages with global packages.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Python virtual environment?
A: A virtual environment isolates Python packages for a project.
Q: How does it help EASY-WORK?
A: The engine has its own environment.

Sources: https://docs.python.org/3/library/venv.html

## uv
id: uv
tags: bootstrap

What is it?
uv is a Python package and project manager.

What does it do in this project?
It installs and runs the engine development tools.

How does it work?
It resolves dependencies and records them in a lockfile.

Why this and not something else?
It provides a repeatable project environment and command runner.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is uv?
A: uv is a Python package and project manager.
Q: How does it help EASY-WORK?
A: It installs and runs the engine development tools.

Sources: https://docs.astral.sh/uv/

## pyproject.toml
id: pyproject-toml
tags: bootstrap

What is it?
pyproject.toml is a configuration file for Python projects.

What does it do in this project?
The engine declares its Python requirement and development tools there.

How does it work?
Tools read the relevant TOML tables.

Why this and not something else?
It keeps project settings in one standard place.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is pyproject.toml?
A: pyproject.toml is a configuration file for Python projects.
Q: How does it help EASY-WORK?
A: The engine declares its Python requirement and development tools there.

Sources: https://packaging.python.org/en/latest/guides/writing-pyproject-toml/

## Node and pnpm
id: node-and-pnpm
tags: bootstrap

What is it?
Node runs JavaScript outside a browser; pnpm manages JavaScript packages.

What does it do in this project?
They build and test the desktop frontend.

How does it work?
pnpm installs the packages recorded in the lockfile; Node runs the tools.

Why this and not something else?
The frontend tools use the JavaScript ecosystem.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Node and pnpm?
A: Node runs JavaScript outside a browser; pnpm manages JavaScript packages.
Q: How does it help EASY-WORK?
A: They build and test the desktop frontend.

Sources: https://pnpm.io/installation

## Rust and Cargo
id: rust-and-cargo
tags: bootstrap

What is it?
Rust is a systems language and Cargo is its package manager and build tool.

What does it do in this project?
The Tauri desktop shell is written in Rust.

How does it work?
Cargo resolves crates and invokes the Rust compiler.

Why this and not something else?
Tauri uses Rust for the native shell.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Rust and Cargo?
A: Rust is a systems language and Cargo is its package manager and build tool.
Q: How does it help EASY-WORK?
A: The Tauri desktop shell is written in Rust.

Sources: https://doc.rust-lang.org/cargo/

## just
id: just
tags: bootstrap

What is it?
just is a command runner.

What does it do in this project?
It gives common project checks short names.

How does it work?
Recipes in the justfile execute the specified commands.

Why this and not something else?
Shared commands reduce differences between local and CI checks.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is just?
A: just is a command runner.
Q: How does it help EASY-WORK?
A: It gives common project checks short names.

Sources: https://just.systems/man/en/

## Linting and formatting
id: linting-and-formatting
tags: bootstrap

What is it?
Linting checks code for problems; formatting makes its layout consistent.

What does it do in this project?
Ruff and ESLint check the engine and UI.

How does it work?
They analyze source files against configured rules.

Why this and not something else?
Automated checks catch routine problems early.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Linting and formatting?
A: Linting checks code for problems; formatting makes its layout consistent.
Q: How does it help EASY-WORK?
A: Ruff and ESLint check the engine and UI.

Sources: https://docs.astral.sh/ruff/

## Unit tests with pytest
id: unit-tests-with-pytest
tags: bootstrap

What is it?
Unit tests check small pieces of behavior.

What does it do in this project?
pytest checks the Python engine skeleton.

How does it work?
pytest discovers test functions and reports failed assertions.

Why this and not something else?
Small checks make regressions easier to locate.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Unit tests with pytest?
A: Unit tests check small pieces of behavior.
Q: How does it help EASY-WORK?
A: pytest checks the Python engine skeleton.

Sources: https://docs.pytest.org/en/stable/getting-started.html

## Continuous integration
id: continuous-integration
tags: bootstrap

What is it?
Continuous integration runs project checks automatically when code changes.

What does it do in this project?
The Windows workflow is configured to run the shared checks.

How does it work?
A hosted runner installs tools and runs commands from the workflow.

Why this and not something else?
It can catch environment and integration problems before merging.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is Continuous integration?
A: Continuous integration runs project checks automatically when code changes.
Q: How does it help EASY-WORK?
A: The Windows workflow is configured to run the shared checks.

Sources: https://docs.github.com/en/actions/about-github-actions/understanding-github-actions

## GitHub Actions
id: github-actions
tags: bootstrap

What is it?
GitHub Actions runs automated workflows in a repository.

What does it do in this project?
The M0 workflow describes Windows checks.

How does it work?
Events trigger jobs made of ordered steps.

Why this and not something else?
It integrates the project checks with GitHub.

Where to look: docs/MASTER-PLAN.md

Quick check
Q: What is GitHub Actions?
A: GitHub Actions runs automated workflows in a repository.
Q: How does it help EASY-WORK?
A: The M0 workflow describes Windows checks.

Sources: https://docs.github.com/en/actions/about-github-actions/understanding-github-actions

## React
id: react
tags: bootstrap

What is it?
React is a library for building user interfaces from components.

What does it do in this project?
The desktop screen uses a React component.

How does it work?
Components describe what to render from their inputs.

Why this and not something else?
It supports the planned component-based interface.

Where to look: apps/desktop

Quick check
Q: What is React?
A: React is a library for building user interfaces from components.
Q: How is it used here?
A: The desktop screen uses a React component.

Sources: https://react.dev/learn

## Tauri
id: tauri
tags: bootstrap

What is it?
Tauri is a toolkit for building desktop applications with a web frontend and a Rust shell.

What does it do in this project?
It provides the native EASY-WORK window.

How does it work?
The shell hosts the frontend in a system webview.

Why this and not something else?
The plan uses it for a small desktop shell.

Where to look: apps/desktop

Quick check
Q: What is Tauri?
A: Tauri is a toolkit for building desktop applications with a web frontend and a Rust shell.
Q: How is it used here?
A: It provides the native EASY-WORK window.

Sources: https://v2.tauri.app/start/

## Vite
id: vite
tags: bootstrap

What is it?
Vite is a frontend development server and build tool.

What does it do in this project?
It serves and bundles the desktop frontend.

How does it work?
Its build command transforms the source into browser assets.

Why this and not something else?
It is the frontend build tool chosen for the skeleton.

Where to look: apps/desktop

Quick check
Q: What is Vite?
A: Vite is a frontend development server and build tool.
Q: How is it used here?
A: It serves and bundles the desktop frontend.

Sources: https://vite.dev/guide/

## Vitest
id: vitest
tags: bootstrap

What is it?
Vitest is a JavaScript and TypeScript test framework.

What does it do in this project?
It runs the desktop component test.

How does it work?
It discovers test files and runs assertions.

Why this and not something else?
It works with the Vite frontend.

Where to look: apps/desktop

Quick check
Q: What is Vitest?
A: Vitest is a JavaScript and TypeScript test framework.
Q: How is it used here?
A: It runs the desktop component test.

Sources: https://vitest.dev/guide/

## Pyright
id: pyright
tags: bootstrap

What is it?
Pyright is a static type checker for Python.

What does it do in this project?
It checks engine source types.

How does it work?
It analyzes annotations without running the program.

Why this and not something else?
It helps detect type mistakes during development.

Where to look: apps/desktop

Quick check
Q: What is Pyright?
A: Pyright is a static type checker for Python.
Q: How is it used here?
A: It checks engine source types.

Sources: https://microsoft.github.io/pyright/

## TypeScript
id: typescript
tags: bootstrap

What is it?
TypeScript adds static types to JavaScript.

What does it do in this project?
The desktop interface uses TypeScript in strict mode.

How does it work?
The compiler checks types and frontend tools build browser JavaScript.

Why this and not something else?
Types help catch mistakes before running the interface.

Where to look: apps/desktop

Quick check
Q: What is TypeScript?
A: TypeScript adds static types to JavaScript.
Q: How is it used here?
A: The desktop interface uses TypeScript in strict mode.

Sources: https://www.typescriptlang.org/docs/

## Tauri sidecar
id: tauri-sidecar
tags: bootstrap

What is it?
A sidecar is an external executable bundled with an application.

What does it do in this project?
The proposed design will use one for the Python engine after the packaging spike.

How does it work?
The shell can launch an external binary as a child process.

Why this and not something else?
It keeps the engine separate from the desktop shell.

Where to look: apps/desktop

Quick check
Q: What is Tauri sidecar?
A: A sidecar is an external executable bundled with an application.
Q: How is it used here?
A: The proposed design will use one for the Python engine after the packaging spike.

Sources: https://v2.tauri.app/develop/sidecar/

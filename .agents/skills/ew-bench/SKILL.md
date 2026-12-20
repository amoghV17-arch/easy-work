---
name: ew-bench
description: Record an EASY-WORK benchmark result, as "ew-bench pointer-replay". Use after a change that could affect latency, CPU, memory or accuracy. Runs replay benchmarks itself, asks the user to run camera benchmarks, writes a dated file with machine details, and compares against the previous run.
---

# Record a benchmark

The scenario name is in the user's message (for example core-pipeline, pointer-replay, live-camera, soak, lab-g1).

1. Look in `docs/benchmarks/` for earlier files with the same scenario. Read the most recent one.
2. Run the benchmark.
   - Replay or synthetic scenarios: run `just bench` yourself.
   - Anything that uses the camera or moves the real mouse (`just bench-live`, `just lab`): do not run it. Give the user the exact command and ask for the output file or the pasted numbers.
3. Collect machine details with PowerShell on Windows: CPU model, core count, RAM, Windows build, camera model, power plan (`powercfg /getactivescheme`), plugged in or on battery. Ask the user for what you cannot read.
4. Create `docs/benchmarks/<yyyy-mm-dd>-<scenario>.md` from `docs/benchmarks/_template.md` with the commit hash, the scenario, the metrics, and the raw output file path.
5. Compare with the previous run for the same scenario. Report each metric as better, same (within 5 percent) or worse. A p95 that is more than 10 percent worse needs an explanation or an issue.
6. Update the budget table in section 9.1 of the plan only if the user says so. Otherwise suggest the change.

Numbers only, no adjectives. Follow `docs/STYLE.md`.

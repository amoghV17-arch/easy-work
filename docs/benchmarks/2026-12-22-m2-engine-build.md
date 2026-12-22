# M2 packaged engine check

- Date: 2026-12-22 UTC.
- Code: uncommitted M2 working tree based on `e72b9a3`.
- Machine: Windows 10 build 19045, Intel i5-7200U, 8 GB RAM, as recorded in M1.
- Build: PyInstaller 6.22.3, one-directory bundle, `engine/easywork.spec`.
- Local staging: `build/m2-release-dist/easywork-engine/`, ignored by Git.
- Bundle size: 370,499,951 bytes (about 353.3 MiB), sum of file sizes.

The executable's embedded Windows manifest was inspected with `pefile` and contains `PerMonitorV2`. The packaged executable was run from the `engine/` directory, which does not contain the bundled model directory. `--check-model` verified the hash, loaded the bundled hand model and closed it. The `--stdio` process returned a valid `engine.hello` response and exited after stdin closed. Neither check opened a camera or injected input.

This is an unsigned staged engine, not a Tauri installer or a clean-account installation. It does not establish multi-monitor pointer correctness. The clean-account installation remains deferred to G2 under ADR 0003. The bundle size has not been optimized.

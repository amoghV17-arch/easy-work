# M1 review and G0 decision

Status: the owner passed G0 with two evidence items deferred, as recorded in [ADR 0003](../adr/0003-defer-g0-evidence.md), and chose to keep the stack in ADR 0001 for M2.

## Evidence

- On the integrated camera, Media Foundation captured about 28 fps at both tested resolutions in the stated normal and dim conditions. DirectShow was slower at 1280 x 720. Each matrix case was run once; the requested MJPG format was not confirmed. [Capture matrix](../benchmarks/2026-12-21-m1-capture-matrix.md)
- Both backends produced hand tracking and cursor movement. A plugged-in Media Foundation run measured capture-to-SendInput-return p95 of 35.02 ms; a later battery run measured 111.48 ms. The two runs were not controlled sufficiently to establish why they differ. These measurements exclude camera exposure and screen display delay. [Pointer measurements](../benchmarks/2026-12-21-m1-pointer.md)
- One rough phone estimate is 125 to 146 ms, conditional on the counted frames corresponding to the reported 240 fps. One estimate cannot establish a median or p95. [Motion estimate](../benchmarks/2026-12-21-m1-motion-to-screen.md)
- An unfiltered cursor moved 110 px horizontally and 126 px vertically while the owner held their hand mostly still. This is an exploratory baseline, not a G1 judgment. [Jitter and mirroring](../benchmarks/2026-12-21-m1-jitter-mirror.md)
- A debug installer was built, and its extracted Tauri app communicated with the bundled Python hello-world on the current account. An actual clean-account installation has not been tested. [Packaging](../benchmarks/2026-12-21-m1-packaged-hello.md)

## Original G0 criteria and deferrals

1. The PyInstaller and Tauri packaging approach has not been installed and run on a clean Windows account.
2. Five people have seen the spike, according to the owner, who reported that all was good. Individual comments were not recorded.
3. The section 9.1 budget has not been replaced with complete, reliable measurements. In particular, phone latency has one approximate observation and the real application's idle use is not measured.

ADR 0001 was accepted by the owner for M2. The two deferred evidence items have not been met.

## Owner decision

The owner passed G0 under the adjustment in ADR 0003, explicitly acknowledging the deferred evidence, and chose to keep the stack in ADR 0001 for M2. G1 remains mandatory before M4 or later.

M1's throwaway code stays on `spike/m1` under the original plan. The reports, learning log and decision records are preserved separately from the experimental code.

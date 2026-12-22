# M2 manual checks

Run these from the repository root in PowerShell. The model is installed by `just setup`.

## Camera and fake output

```powershell
.\engine\.venv\Scripts\python.exe tools\bench\live_bench.py --seconds 60
```

The command opens the default camera, uses Media Foundation and tracks one hand. Keep a hand visible. It sends pointer updates to a fake adapter, so it does not move the cursor. The terminal says when the camera is active. Press Ctrl+C to stop early.

The final JSON includes three monotonic timestamps: capture completed, tracking completed, and fake output completed. Its p95 measurements start after the camera read and end after fake output. They do not measure SendInput or motion to screen. The test closes the camera when it finishes.

## Camera lifecycle

```powershell
.\engine\.venv\Scripts\python.exe tools\bench\lifecycle_check.py
```

This opens the camera three times in sequence. It checks cleanup after a simulated tracker error, after an explicit stop request, and after the engine's input closes. Each new open also checks that the preceding camera session released the device. It sends no real input. Once it finishes, check that the camera light is off.

## Windows cursor adapter

```powershell
.\engine\.venv\Scripts\python.exe tools\bench\cursor_check.py
```

This moves the cursor to the center of the virtual desktop for two seconds, then returns it to its original position. It sends no button or wheel events. Run it yourself when ready, and report whether the movement and return worked.

These checks do not establish M3 air mouse reliability. The M2 live camera check and real cursor adapter check are separate, so the camera test cannot move your cursor.

The JSON-lines engine uses fake action input by default. Starting it with `--enable-actions` permits its experimental open-palm recognizer to send a media play/pause key. The switch does not enable cursor movement.

`engine/easywork.manifest` specifies per-monitor DPI awareness. The local PyInstaller engine build embeds it; see [the build check](benchmarks/2026-12-22-m2-engine-build.md). The standalone cursor check sets DPI awareness for its own process. Multi-monitor behavior remains an M3 check.

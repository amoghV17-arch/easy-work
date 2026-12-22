# M2 live camera with fake output

- Date: 2026-12-22, reported by the user.
- Code: uncommitted working tree on `m2-engine-core`, based on `e72b9a3`.
- Machine: Intel i5-7200U, 8 GB RAM, Windows 10 build 19045, integrated camera, as recorded in M1.
- Power source: battery, confirmed by the user. Lighting was not recorded.
- Command: `.\engine\.venv\Scripts\python.exe tools\bench\live_bench.py --seconds 60`.
- Backend: Media Foundation, requested 640 by 480. Fake input was used; the cursor was not moved by this test.

The user reported that the camera light turned off when the test completed.

```json
{
  "running": false,
  "error": null,
  "processed_frames": 1277,
  "callback_latency_p95": {
    "tracking_ms": 109.087,
    "pointer_ms": 0.4584,
    "software_ms": 109.2145
  },
  "last_timestamps_ns": [196191742350600, 196191860694900, 196191861010300],
  "elapsed_seconds_including_setup": 78.7,
  "fake_output_samples": 1276,
  "active_seconds": 60.01,
  "processed_fps": 21.28
}
```

Timing starts after the camera read and ends after fake output. It does not include exposure, actual SendInput, or screen presentation. Setup and shutdown together account for the difference between the total and active durations; the run did not measure them separately. The earlier M1 runs used different instrumentation and conditions, so this is not a controlled comparison. The three recorded timestamps are the last sample, not percentile values.

The 21.28 processed fps is below the plan's provisional 25 fps target. The 109.2145 ms fake-output p95 exceeds the provisional 40 ms software-latency target, although it is not the same measurement as real SendInput latency. This is a single battery run and is not a G1 decision. Check performance again as part of M3 under documented conditions.

The user also ran `tools/bench/cursor_check.py` separately and confirmed that the cursor moved to the center and returned. That test did not measure injection latency or exercise buttons or wheel input.

The user ran `tools/bench/lifecycle_check.py` on 2026-12-22. A simulated tracker failure, an explicit stop request, and stdin closure all completed successfully. The camera reopened for the later cases, and the user confirmed the camera light was off after the last case. The failure was injected by the test; it was not a physical camera disconnect.

After that run, the engine was changed to report a failed capture-thread cleanup and prevent a restart in the same process. The added failure cases are covered with fake devices; they were not reproduced on the camera.

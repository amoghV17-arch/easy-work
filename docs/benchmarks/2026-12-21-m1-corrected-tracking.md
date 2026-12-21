# M1 tracking with the performance counter

Date: 2026-12-21. Run by the owner on `spike/m1`; scripts were uncommitted.

## Conditions

- Intel Core i5-7200U, 2 cores, 4 logical processors, 8 GB RAM.
- Windows 10 Pro build 19045; Integrated Camera, index 0, DirectShow.
- Right hand visible; input not mirrored; preview enabled; 60-second requested duration.
- The owner tilted the laptop slightly sideways relative to the earlier runs and suspected better lighting. Power source, power plan and other running applications were not recorded at test time.
- Both measurements use `perf_counter_ns`. Latency starts immediately after the camera read and ends when the result is received. It includes processing and scheduling after the read; it does not include exposure, camera-driver delay, cursor injection or display delay.

## Results

| Measure | Video | Live stream |
|---|---:|---:|
| Elapsed | 61.25 s | 60.98 s |
| Frames submitted / results | 1,048 / 1,048 | 1,401 / 1,128 |
| Result fps | 17.11 | 18.50 |
| Capture-to-result p50 | 39.31 ms | 60.82 ms |
| Capture-to-result p95 | 88.92 ms | 106.69 ms |
| Capture-to-result p99 | 107.12 ms | 125.09 ms |
| Mean process CPU as fraction of the machine total | 23.70% | 32.54% |
| Peak sampled process RSS | 159.22 MiB | 161.57 MiB |
| Failed reads | 0 | 0 |
| Handedness labels | Right 997 | Right 1,128 |

These capture-to-result p95 values exceed the plan's initial 25 ms tracking target. The earlier video run produced a much higher result rate, but used a coarse clock for latency and did not record enough conditions for a controlled comparison. Neither run measures pointer or motion-to-screen latency. Live mode returned fewer results than submissions; frame dropping is expected when busy, but the reason for this run's latency cannot be established from these totals alone.

## Commands

```powershell
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\track.py --backend dshow --mode video --seconds 60
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\track.py --backend dshow --mode live --seconds 60
```

Source: owner-provided console output. After these runs, the script gained stage timing and an optional no-preview mode. Those additions were not present during the measurements above. No raw frames were saved.

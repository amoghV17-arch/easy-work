# M1 initial camera and tracking measurements

Date: 2026-12-21. Run by the owner on `spike/m1`; scripts were uncommitted.

## Conditions

- Intel Core i5-7200U, 2 cores, 4 logical processors, 8 GB RAM.
- Windows 10 Pro build 19045; Integrated Camera, index 0.
- Both camera tests requested 640 x 480 and the default format for 15 seconds. Normal lighting was requested; exact light level and power source were not recorded. Balanced power plan was observed separately.
- Tracking used DirectShow, a right hand, no input mirroring and a nominal 60-second run. The preview was enabled.

## Capture results

| Backend | Frames | Elapsed | Measured fps | Failed reads | Reported fps |
|---|---:|---:|---:|---:|---:|
| DirectShow | 430 | 15.00 s | 28.67 | 0 | -1 |
| Media Foundation | 432 | 15.00 s | 28.80 | 0 | 30 |

Both reported 640 x 480. The returned four-character codes included non-printable or non-ASCII characters and cannot be interpreted as a reliable codec name.

## Initial tracking results

The original script used Python 3.12's `time.monotonic_ns()` on this Windows machine. `time.get_clock_info('monotonic')` reports a 15.625 ms resolution. Treat the latency percentiles below as coarse exploratory values, not valid evidence for the latency budget. The script has since been changed to use `perf_counter_ns()`, whose reported resolution is 0.0001 ms. Repeat both tracking runs before comparing latency.

| Measure | Video mode | Live-stream mode |
|---|---:|---:|
| Elapsed | 61.08 s | 61.67 s |
| Submitted / results | 1,667 / 1,667 | 1,586 / 1,310 |
| Result fps | 27.29 | 21.24 |
| Capture-to-result p50 / p95 / p99 | 16 / 31 / 46 ms | 47 / 94 / 109 ms |
| Mean process CPU, fraction of total machine | 17.00% | 31.28% |
| Peak sampled process RSS | 160.13 MiB | 160.47 MiB |
| Failed camera reads | 0 | 0 |
| Hand labels | Right 1,594; Left 6 | Right 1,261; Left 15 |

Capture-to-result begins after a camera read and includes colour conversion and result handling. It excludes camera exposure and display delay. The live mode returned fewer results than submissions; the cause and the performance difference need further investigation. The label counts are observations, not a validated handedness convention. Pointer and software-to-injection times were not measured.

## Commands

```powershell
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\capture.py --backend dshow --seconds 15
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\capture.py --backend msmf --seconds 15
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\track.py --backend dshow --mode video --seconds 60
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\track.py --backend dshow --mode live --seconds 60
```

The commands are the same after the clock change, but the latency results in this file came from the original script. Source: output supplied by the owner in chat. No raw camera frames were saved.

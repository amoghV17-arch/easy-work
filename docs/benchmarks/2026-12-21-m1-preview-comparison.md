# M1 preview comparison

Date: 2026-12-21. Run by the owner on `spike/m1`; scripts were uncommitted. The requested setup was the same laptop angle and lighting for both tests. Power source was not provided.

Machine: Intel Core i5-7200U, 8 GB RAM, Windows 10 Pro build 19045, integrated camera index 0. Both runs used DirectShow, video mode, no input mirroring, and a requested duration of 30 seconds. Times start after a camera read and exclude camera exposure and display delay. Stage percentiles are computed separately and should not be added together to produce an overall percentile.

| Measure | Preview | No preview |
|---|---:|---:|
| Elapsed | 31.14 s | 30.98 s |
| Submitted / results | 533 / 533 | 627 / 627 |
| Result fps | 17.12 | 20.24 |
| Capture-to-result p50 / p95 / p99 | 56.43 / 90.33 / 107.56 ms | 48.51 / 96.82 / 130.68 ms |
| Frame age p50 / p95 / p99 | 8.83 / 40.15 / 50.70 ms | 8.12 / 37.86 / 52.57 ms |
| Preparation p50 / p95 / p99 | 0.98 / 1.50 / 1.82 ms | 0.69 / 1.27 / 2.28 ms |
| Inference p50 / p95 / p99 | 43.56 / 62.08 / 66.21 ms | 37.50 / 74.04 / 103.84 ms |
| Mean process CPU as fraction of total machine | 30.06% | 24.89% |
| Peak sampled process RSS | 159.48 MiB | 155.49 MiB |
| Handedness labels | Right 530, Left 3 | None |
| Failed camera reads | 0 | 0 |

The preview run detected a hand in all 533 results; the no-preview run detected none. The owner confirmed that their hand was absent during the no-preview run. These runs therefore do not isolate preview overhead, and their differing inference times should not be attributed to preview alone. Pointer and software-to-injection times were not measured.

## Commands

```powershell
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\track.py --backend dshow --mode video --seconds 30
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\track.py --backend dshow --mode video --seconds 30 --no-preview
```

Source: owner-provided console output. No raw frames were saved.

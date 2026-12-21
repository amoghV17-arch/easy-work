# M1 camera capture matrix

Date: 2026-12-21. Run by the owner on `spike/m1`; scripts were uncommitted. Machine: Intel Core i5-7200U, 8 GB RAM, Windows 10 Pro build 19045, integrated camera index 0. The owner selected normal and dim lighting; light levels, power source and power plan were not recorded. Each measurement requested 10 seconds. This is capture only and does not depend on a hand being visible.

| Backend | Requested size | Requested format | Normal fps | Dim fps | Failed reads |
|---|---|---|---:|---:|---:|
| DirectShow | 640 x 480 | default | 27.55 | 19.43 | 0 |
| DirectShow | 640 x 480 | MJPG | 28.06 | 24.30 | 0 |
| DirectShow | 1280 x 720 | default | 9.44 | 7.09 | 0 |
| DirectShow | 1280 x 720 | MJPG | 9.46 | 7.09 | 0 |
| Media Foundation | 640 x 480 | default | 28.78 | 28.42 | 0 |
| Media Foundation | 640 x 480 | MJPG | 28.45 | 28.48 | 0 |
| Media Foundation | 1280 x 720 | default | 28.41 | 28.37 | 0 |
| Media Foundation | 1280 x 720 | MJPG | 28.36 | 28.47 | 0 |

Each backend reported the requested dimensions. The owner did not put their hand in frame for the first two normal-light cases; capture fps does not require a hand, so this does not invalidate those measurements. All DirectShow cases reported fps as -1 and raw format code `0xe436eb7d`; all Media Foundation cases reported 30 fps and raw format code `0x00000016`. Neither code was a readable four-character codec, and the requested MJPG format was not independently confirmed. Do not infer that MJPG was accepted or caused a difference.

In these single 10-second runs, Media Foundation sustained about 28 fps at both requested sizes in the two lighting conditions, while DirectShow was much slower at 1280 x 720. The tests did not measure tracking quality or latency, exposure, or repeatability. The results are a reason to investigate Media Foundation, not a final backend decision.

Commands:

```powershell
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\capture_matrix.py --lighting normal
.\tools\spike\m1\.venv\Scripts\python.exe tools\spike\m1\capture_matrix.py --lighting dim
```

Source: owner-provided console output. No raw frames were saved.

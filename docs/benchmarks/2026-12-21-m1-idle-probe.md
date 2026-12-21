# M1 offline idle probe

Date: 2026-12-21. Run by the agent; branch `spike/m1`, base commit `e6964be`, spike source uncommitted. Windows 10 Pro build 19045, Intel Core i5-7200U with 4 logical processors, 8 GB RAM, Balanced power plan, charger connected, battery at 92% when recorded. Background activity was not controlled.

## Scenario

Ten one-second samples of a waiting Python 3.12 process tree, first with standard-library startup only and then with MediaPipe and the hand-landmarker model loaded. No camera or input injection was used. Startup measures process spawn until the worker reports ready, once per scenario. CPU is the sum of process CPU percentages divided by four logical processors. RSS is summed over the worker and its child processes and can double-count shared memory. These are exploratory stand-ins, not the complete EASY-WORK application or its eventual idle state.

| Metric | Plain | Model loaded |
|---|---:|---:|
| Startup to ready | 255.99 ms | 3,019.18 ms |
| Mean / maximum sampled process-tree CPU as percent of machine capacity | 0 / 0 | 0 / 0 |
| Mean / maximum sampled process-tree RSS | 20.31 / 20.31 MiB | 119.09 / 119.09 MiB |
| Processes sampled | 2 | 2 |

Both probes measured zero CPU in the ten one-second samples at psutil's reported precision; this is not proof of exactly zero CPU consumption. The first attempted measurement counted only the Windows virtual-environment launcher and excluded its child; it was discarded and the probe was corrected before recording these results. There is no previous comparable measurement. No product-level budget or clean-account packaging claim follows from this probe.

Command: `tools/spike/m1/.venv/Scripts/python.exe tools/spike/m1/idle_probe.py --seconds 10`.

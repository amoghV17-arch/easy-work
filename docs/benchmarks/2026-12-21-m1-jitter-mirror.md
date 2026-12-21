# M1 mirrored hand and raw cursor jitter

Date: 2026-12-21. Run by the owner on `spike/m1`; scripts were uncommitted. Machine: Intel Core i5-7200U, 8 GB RAM, Windows 10 Pro build 19045, integrated camera index 0. Media Foundation, video mode, mirrored input, preview on, 640 x 480 frames. Windows reported battery power at 91%. Screen resolution, display scaling and lighting were not recorded.

## Results

The owner was asked to show the right hand and confirmed holding it mostly still. With mirrored input the reported handedness was Left for all 264 detected-hand results. Earlier unmirrored right-hand runs were mostly labeled Right. This is an observation for this camera and setup, not a universal guarantee.

The 10.01-second jitter window contained 264 cursor-position samples. Peak-to-peak movement was 110 px horizontally and 126 px vertically. Gaps over 0.5 seconds reset the sampling window. The spike used raw cursor movement, without the M3 filter or calibration; the figure can include hand motion and was not measured with the screen conditions specified by G1. It is not a G1 pass or fail.

The run returned 268 tracking results, 264 pointer samples and 25.79 active results per second. Capture-to-result p50 / p95 / p99 was 30.55 / 58.26 / 77.22 ms; capture-to-SendInput-return was 30.59 / 57.09 / 74.37 ms. Those timings exclude exposure and display delay and use different sample sets. The run was on battery; lighting and power plan were not recorded. No failed camera reads were reported.

Command: `tools/spike/m1/.venv/Scripts/python.exe tools/spike/m1/track.py --backend msmf --mode video --seconds 25 --move-pointer --mirror --jitter`.

Source: owner-provided console output and confirmation that the hand was mostly still. No webcam frames were saved by the spike.

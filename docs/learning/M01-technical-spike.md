---
milestone: M01
title: Technical spike
status: done
created: 2026-12-21
---

# M01 learning log: Technical spike

## Webcam capture with OpenCV
id: webcam-capture-with-opencv
tags: m1, spike

What is it?
OpenCV provides tools for reading frames from a camera.

What does it do in this project?
The spike uses VideoCapture to measure camera output.

How does it work?
A program opens a device, reads frames and releases it.

Why this and not something else?
It supports the two Windows camera backends being compared.

Where to look: docs/benchmarks/2026-12-21-m1-capture-matrix.md

Quick check
Q: What is Webcam capture with OpenCV?
A: OpenCV provides tools for reading frames from a camera.
Q: How is it used in EASY-WORK?
A: The spike uses VideoCapture to measure camera output.

Sources: https://docs.opencv.org/4.x/d8/dfe/classcv_1_1VideoCapture.html

## DirectShow and Media Foundation
id: directshow-and-media-foundation
tags: m1, spike

What is it?
DirectShow and Media Foundation are Windows media interfaces.

What does it do in this project?
The spike compares them as OpenCV camera backends.

How does it work?
The program requests one backend when opening the camera.

Why this and not something else?
Their behavior can differ for the same device.

Where to look: docs/benchmarks/2026-12-21-m1-capture-matrix.md

Quick check
Q: What is DirectShow and Media Foundation?
A: DirectShow and Media Foundation are Windows media interfaces.
Q: How is it used in EASY-WORK?
A: The spike compares them as OpenCV camera backends.

Sources: https://docs.opencv.org/4.x/d4/d15/group__videoio__flags__base.html

## MJPG and raw frames
id: mjpg-and-raw-frames
tags: m1, spike

What is it?
MJPG is a video format based on JPEG images; a raw frame is uncompressed image data.

What does it do in this project?
The capture matrix requests MJPG or the default format.

How does it work?
The camera and backend decide which requested settings they accept.

Why this and not something else?
The comparison can reveal camera-specific performance differences; MJPG acceptance was not confirmed here.

Where to look: docs/benchmarks/2026-12-21-m1-capture-matrix.md

Quick check
Q: What is MJPG and raw frames?
A: MJPG is a video format based on JPEG images; a raw frame is uncompressed image data.
Q: How is it used in EASY-WORK?
A: The capture matrix requests MJPG or the default format.

Sources: https://docs.opencv.org/4.x/d4/d15/group__videoio__flags__base.html https://learn.microsoft.com/windows-hardware/drivers/stream/network-cameras

## Frame rate and exposure
id: frame-rate-and-exposure
tags: m1, spike

What is it?
Frame rate counts images per second; exposure describes how long a camera gathers light.

What does it do in this project?
The spike measures capture rate in normal and dim light.

How does it work?
The program counts successful reads over elapsed time.

Why this and not something else?
Actual capture rate is more useful than assuming the requested rate.

Where to look: docs/benchmarks/2026-12-21-m1-capture-matrix.md

Quick check
Q: What is Frame rate and exposure?
A: Frame rate counts images per second; exposure describes how long a camera gathers light.
Q: How is it used in EASY-WORK?
A: The spike measures capture rate in normal and dim light.

Sources: https://docs.opencv.org/4.x/d4/d15/group__videoio__flags__base.html

## MediaPipe Hand Landmarker
id: mediapipe-hand-landmarker
tags: m1, spike

What is it?
Hand Landmarker is a MediaPipe task that finds hand landmarks in images.

What does it do in this project?
The spike tests it on the local webcam.

How does it work?
A model estimates points and handedness from image data.

Why this and not something else?
It is the proposed tracker to test before freezing the stack.

Where to look: docs/spikes/m1.md

Quick check
Q: What is MediaPipe Hand Landmarker?
A: Hand Landmarker is a MediaPipe task that finds hand landmarks in images.
Q: How is it used in EASY-WORK?
A: The spike tests it on the local webcam.

Sources: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker

## The 21 hand landmarks
id: the-21-hand-landmarks
tags: m1, spike

What is it?
Hand Landmarker returns 21 landmark points for each detected hand.

What does it do in this project?
The pointer spike follows the midpoint of landmarks 5 and 9.

How does it work?
The points represent positions such as the wrist and finger joints.

Why this and not something else?
A knuckle-based anchor can be compared with fingertip pointing.

Where to look: docs/spikes/m1.md

Quick check
Q: What is The 21 hand landmarks?
A: Hand Landmarker returns 21 landmark points for each detected hand.
Q: How is it used in EASY-WORK?
A: The pointer spike follows the midpoint of landmarks 5 and 9.

Sources: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker

## Normalized coordinates
id: normalized-coordinates
tags: m1, spike

What is it?
Normalized image coordinates express a position relative to image dimensions.

What does it do in this project?
The spike maps a landmark midpoint to a screen position.

How does it work?
An x coordinate of 0 is at one image edge and 1 at the other.

Why this and not something else?
Relative positions can be mapped without fixing one camera resolution.

Where to look: docs/benchmarks/2026-12-21-m1-pointer.md

Quick check
Q: What is Normalized coordinates?
A: Normalized image coordinates express a position relative to image dimensions.
Q: How is it used in EASY-WORK?
A: The spike maps a landmark midpoint to a screen position.

Sources: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker

## Running modes
id: running-modes
tags: m1, spike

What is it?
MediaPipe tasks support image, video and live-stream modes.

What does it do in this project?
M1 compares video and live-stream hand tracking.

How does it work?
Video calls return results synchronously; live-stream calls use a callback.

Why this and not something else?
The comparison measures behavior on this machine.

Where to look: docs/spikes/m1.md

Quick check
Q: What is Running modes?
A: MediaPipe tasks support image, video and live-stream modes.
Q: How is it used in EASY-WORK?
A: M1 compares video and live-stream hand tracking.

Sources: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/python

## Latency and throughput
id: latency-and-throughput
tags: m1, spike

What is it?
Latency is the time for an individual operation; throughput is the amount processed per unit time.

What does it do in this project?
The spike reports time to a result and results per second.

How does it work?
Timestamps measure elapsed time and counts measure output rate.

Why this and not something else?
A good frame rate alone does not describe response delay.

Where to look: docs/spikes/m1.md

Quick check
Q: What is Latency and throughput?
A: Latency is the time for an individual operation; throughput is the amount processed per unit time.
Q: How is it used in EASY-WORK?
A: The spike reports time to a result and results per second.

Sources: https://docs.python.org/3.12/library/time.html https://docs.cloud.google.com/load-balancing/docs/backend-service-load-testing

## Percentiles
id: percentiles
tags: m1, spike

What is it?
A percentile summarizes a position in an ordered set of measurements.

What does it do in this project?
The spike reports p50, p95 and p99 timings.

How does it work?
The measurements are sorted and values are estimated at the requested positions.

Why this and not something else?
Tail percentiles show slow cases that an average can hide.

Where to look: docs/spikes/m1.md

Quick check
Q: What is Percentiles?
A: A percentile summarizes a position in an ordered set of measurements.
Q: How is it used in EASY-WORK?
A: The spike reports p50, p95 and p99 timings.

Sources: https://docs.python.org/3.12/library/statistics.html

## Monotonic clock
id: monotonic-clock
tags: m1, spike

What is it?
A monotonic clock is a clock that cannot go backwards.

What does it do in this project?
The spike uses perf_counter_ns for elapsed timings.

How does it work?
It subtracts readings from the same clock.

Why this and not something else?
Elapsed measurements should not change when the wall clock is adjusted.

Where to look: docs/spikes/m1.md

Quick check
Q: What is Monotonic clock?
A: A monotonic clock is a clock that cannot go backwards.
Q: How is it used in EASY-WORK?
A: The spike uses perf_counter_ns for elapsed timings.

Sources: https://docs.python.org/3.12/library/time.html

## Threads and the GIL
id: threads-and-the-gil
tags: m1, spike

What is it?
Threads let parts of a process make progress independently; CPython normally uses a global interpreter lock for Python execution.

What does it do in this project?
The spike uses a capture thread and a tracking loop.

How does it work?
The capture thread replaces the latest frame while the loop processes available frames.

Why this and not something else?
It tests whether processing can use recent frames without waiting for every older frame.

Where to look: docs/spikes/m1.md

Quick check
Q: What is Threads and the GIL?
A: Threads let parts of a process make progress independently; CPython normally uses a global interpreter lock for Python execution.
Q: How is it used in EASY-WORK?
A: The spike uses a capture thread and a tracking loop.

Sources: https://docs.python.org/3.12/library/threading.html

## Profiling
id: profiling
tags: m1, spike

What is it?
Profiling is measuring how a program spends time or resources.

What does it do in this project?
The spike records timing stages and samples process CPU and memory.

How does it work?
It measures intervals and takes periodic process readings.

Why this and not something else?
Measurements can show where to investigate before changing the design.

Where to look: docs/spikes/m1.md

Quick check
Q: What is Profiling?
A: Profiling is measuring how a program spends time or resources.
Q: How is it used in EASY-WORK?
A: The spike records timing stages and samples process CPU and memory.

Sources: https://docs.python.org/3.12/library/profile.html

## PyInstaller
id: pyinstaller
tags: m1, spike

What is it?
PyInstaller bundles a Python application and dependencies for distribution.

What does it do in this project?
M1 builds a small onedir hello-world engine.

How does it work?
Its analysis collects the interpreter and required modules into a folder.

Why this and not something else?
The spike tests packaging before adopting it for the real engine.

Where to look: docs/benchmarks/2026-12-21-m1-packaged-hello.md

Quick check
Q: What is PyInstaller?
A: PyInstaller bundles a Python application and dependencies for distribution.
Q: How is it used in EASY-WORK?
A: M1 builds a small onedir hello-world engine.

Sources: https://pyinstaller.org/en/stable/operating-mode.html

## Sidecar process
id: sidecar-process
tags: m1, spike

What is it?
A sidecar is a separate executable shipped with an application.

What does it do in this project?
The Tauri packaging spike launches a Python hello-world sidecar.

How does it work?
The parent starts the child and exchanges data through standard streams.

Why this and not something else?
This tests the planned separation of shell and engine.

Where to look: docs/benchmarks/2026-12-21-m1-packaged-hello.md

Quick check
Q: What is Sidecar process?
A: A sidecar is a separate executable shipped with an application.
Q: How is it used in EASY-WORK?
A: The Tauri packaging spike launches a Python hello-world sidecar.

Sources: https://v2.tauri.app/develop/sidecar/

## WebView2
id: webview2
tags: m1, spike

What is it?
WebView2 lets Windows applications display web content.

What does it do in this project?
Tauri uses it to show the desktop interface.

How does it work?
The app hosts web content inside a native Windows window.

Why this and not something else?
Tauri uses the system webview on Windows.

Where to look: apps/desktop/src-tauri/tauri.conf.json

Quick check
Q: What is WebView2?
A: WebView2 lets Windows applications display web content.
Q: How is it used in EASY-WORK?
A: Tauri uses it to show the desktop interface.

Sources: https://learn.microsoft.com/en-us/microsoft-edge/webview2/

## SendInput
id: sendinput
tags: m1, spike

What is it?
SendInput is a Windows function that inserts synthetic input events.

What does it do in this project?
The M1 pointer spike sends cursor movement only.

How does it work?
It supplies a mouse input structure to Windows.

Why this and not something else?
The spike measures this proposed Windows input path.

Where to look: docs/benchmarks/2026-12-21-m1-pointer.md

Quick check
Q: What is SendInput?
A: SendInput is a Windows function that inserts synthetic input events.
Q: How is it used in EASY-WORK?
A: The M1 pointer spike sends cursor movement only.

Sources: https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-sendinput

## Process CPU and memory
id: process-cpu-and-memory
tags: m1, spike

What is it?
Process metrics describe resource use by a running program.

What does it do in this project?
The spike samples CPU and resident memory with psutil.

How does it work?
It takes periodic readings while the experiment runs.

Why this and not something else?
The numbers help evaluate the stack on this machine.

Where to look: docs/benchmarks/2026-12-21-m1-idle-probe.md

Quick check
Q: What is Process CPU and memory?
A: Process metrics describe resource use by a running program.
Q: How is it used in EASY-WORK?
A: The spike samples CPU and resident memory with psutil.

Sources: https://psutil.readthedocs.io/

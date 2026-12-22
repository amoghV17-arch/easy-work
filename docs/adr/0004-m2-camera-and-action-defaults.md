# ADR 0004: M2 camera and action defaults

Status: accepted
Date: 2026-12-22

## Context

The M1 spike measured two Windows camera backends on one integrated camera. M2 also needs a working open-palm to media-action path, but the engine does not yet have the air mouse safety and calibration work planned for M3.

## Options considered

- Default to DirectShow. For: it worked in the spike. Against: its 720p capture rate was much lower on the tested camera.
- Default to Media Foundation. For: the tested camera delivered about 28 fps in the capture matrix at both requested sizes. Against: other cameras may behave differently.
- Enable the experimental media action whenever tracking starts. For: the action is immediately visible. Against: an uncalibrated recognition can change media playback unexpectedly.
- Use fake action input by default and require an explicit switch for real media input. For: ordinary M2 tracking cannot send a media key. Against: a real action needs a separate opt-in check.

## Decision

Use Media Foundation at 640 by 480 for M2 capture. Run recognition against fake action input by default; `--enable-actions` explicitly enables the experimental media key. Device names from Windows Plug and Play are candidates, not OpenCV indices.

## Consequences

The default follows measurements from one camera, and the real action path is not exercised by ordinary tests. Camera choice and backend fallback need more work before broad release. The 2026-12-22 battery run was below the provisional frame-rate and fake-output latency targets, so M3 must measure and tune the live path rather than assume this default meets G1.

## Revisit when

A second camera fails with the default backend, M3 measurements show a better configuration, or product activation and safety controls replace the experimental action switch.

## Evidence

See [M1 camera matrix](../benchmarks/2026-12-21-m1-capture-matrix.md), [M2 live camera](../benchmarks/2026-12-22-m2-live-camera.md), and [M2 manual checks](../m2-testing.md).

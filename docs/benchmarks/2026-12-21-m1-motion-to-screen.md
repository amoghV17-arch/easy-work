# M1 motion-to-screen estimate

Date: 2026-12-21. The owner reported one approximate count of 30 to 35 frames between the start of right-to-left hand motion and cursor motion. The owner previously reported a phone slow-motion recording setting of 240 fps. If the counted video contains distinct captured frames at 240 fps, this corresponds to approximately 125 to 146 ms (`frames / 240 * 1000`).

This is one rough observation, not a median or p95. The counting uncertainty, video playback or export frame rate, display characteristics and exact onset frames were not independently checked. The user did not share the video; no frames were recorded or inspected by the spike. The result does not establish that the 100 ms median or 150 ms p95 starting target is met.

The associated Media Foundation run on battery recorded software-to-injection p95 of 111.48 ms; see [the pointer benchmark](2026-12-21-m1-pointer.md). Software latency and this phone estimate use different observations and cannot be subtracted to derive camera or display latency.

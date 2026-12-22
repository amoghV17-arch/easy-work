"""Manual camera benchmark. Uses fake output and never moves the cursor."""

import argparse
import json
import sys
import time
from pathlib import Path
from threading import Event

from easywork.capture.opencv import CameraSource
from easywork.core.clock import SystemClock
from easywork.core.types import HandObservation
from easywork.platform.fake import FakeInjector
from easywork.runtime import EngineRuntime
from easywork.tracking.mediapipe import MediaPipeTracker


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=60)
    parser.add_argument("--models-dir", type=Path, default=Path("models"))
    args = parser.parse_args()
    if args.seconds <= 0:
        parser.error("--seconds must be positive")
    clock = SystemClock()
    output = FakeInjector()

    def fake_pointer(obs: HandObservation) -> None:
        point = obs.landmarks[9]
        x = round(max(0.0, min(1.0, point.x)) * 65535)
        y = round(max(0.0, min(1.0, point.y)) * 65535)
        output.move_abs(x, y)

    runtime = EngineRuntime(
        lambda: CameraSource(clock),
        lambda: MediaPipeTracker(
            args.models_dir / "hand_landmarker.task", args.models_dir / "models.lock.json", clock
        ),
        clock,
        fake_pointer,
    )
    start = time.perf_counter()
    active_start: float | None = None
    active_end: float | None = None
    try:
        runtime.start()
        active_start = time.perf_counter()
        print("Camera is active. Keep one hand visible; Ctrl+C stops the test.", file=sys.stderr)
        deadline = time.perf_counter() + args.seconds
        while runtime.diagnostics()["running"] and time.perf_counter() < deadline:
            Event().wait(min(0.1, max(0, deadline - time.perf_counter())))
    except KeyboardInterrupt:
        pass
    finally:
        active_end = time.perf_counter()
        runtime.stop()
    result = runtime.diagnostics()
    result["elapsed_seconds_including_setup"] = round(time.perf_counter() - start, 2)
    result["fake_output_samples"] = len(output.events)
    if active_start is not None and active_end is not None:
        active_seconds = active_end - active_start
        result["active_seconds"] = round(active_seconds, 2)
        result["processed_fps"] = round(int(result["processed_frames"]) / active_seconds, 2)
    result["note"] = (
        "Times start after camera read and end after fake output. "
        "They do not measure SendInput or motion to screen."
    )
    print(json.dumps(result, indent=2))
    return 1 if result["error"] else 0


if __name__ == "__main__":
    sys.exit(main())

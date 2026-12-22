"""Record landmark observations, without recording camera frames."""

import argparse
import sys
from pathlib import Path
from threading import Event

from easywork.capture.opencv import CameraSource
from easywork.core.clock import SystemClock
from easywork.core.types import HandObservation
from easywork.replay import write_observation
from easywork.runtime import EngineRuntime
from easywork.tracking.mediapipe import MediaPipeTracker


def recording_path(path: Path) -> Path:
    if path.parent == Path(".") and not path.suffix:
        return Path("recordings") / f"{path.name}.jsonl"
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="new landmark JSONL file")
    parser.add_argument("--seconds", type=float, default=60)
    parser.add_argument("--models-dir", type=Path, default=Path("models"))
    args = parser.parse_args()
    if args.seconds <= 0:
        parser.error("--seconds must be positive")
    clock = SystemClock()
    output = recording_path(args.file)
    if output.parent == Path("recordings"):
        output.parent.mkdir(exist_ok=True)
    with output.open("x", encoding="utf-8", newline="\n") as stream:
        count = 0

        def record(observation: HandObservation) -> None:
            nonlocal count
            write_observation(stream, observation)
            count += 1

        runtime = EngineRuntime(
            lambda: CameraSource(clock),
            lambda: MediaPipeTracker(
                args.models_dir / "hand_landmarker.task", args.models_dir / "models.lock.json", clock
            ),
            clock,
            record,
        )
        try:
            runtime.start()
            remaining = args.seconds
            while remaining > 0 and runtime.diagnostics()["running"]:
                delay = min(0.25, remaining)
                Event().wait(delay)
                remaining -= delay
        except KeyboardInterrupt:
            pass
        finally:
            runtime.stop()
        result = runtime.diagnostics()
        if result["error"]:
            print(f"Recording stopped: {result['error']}", file=sys.stderr)
            return 1
        print(f"Saved {count} landmark observations to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

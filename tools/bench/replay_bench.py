"""Time synthetic landmark feature and recognition work without a camera."""

import json
import math
import statistics
import time

from easywork.core.types import HandObservation, Landmark
from easywork.features import compute_features
from easywork.recognition import OpenPalmRecognizer


def main() -> None:
    points = tuple(Landmark(float(i) / 21, float(i % 3) / 3, 0) for i in range(21))
    observation = HandObservation(0, 0, 1, "right", 1, points)
    recognizer = OpenPalmRecognizer()
    samples = []
    for _ in range(10_000):
        start = time.perf_counter_ns()
        recognizer.update(compute_features(observation))
        samples.append(time.perf_counter_ns() - start)
    samples.sort()
    print(json.dumps({
        "scenario": "synthetic feature extraction and open-palm recognition",
        "samples": len(samples),
        "p50_ms": statistics.median(samples) / 1_000_000,
        "p95_ms": samples[math.ceil(len(samples) * 0.95) - 1] / 1_000_000,
        "note": "Excludes camera capture, model inference, IPC and operating-system input.",
    }, indent=2))


if __name__ == "__main__":
    main()

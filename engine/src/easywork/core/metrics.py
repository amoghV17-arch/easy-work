"""Bounded latency samples, with nearest-rank percentiles."""

from collections import deque
from math import ceil
from threading import Lock


class Metrics:
    def __init__(self, capacity: int = 1024) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._samples: deque[tuple[int, int, int]] = deque(maxlen=capacity)
        self._lock = Lock()

    def record(self, grab_ns: int, done_ns: int, out_ns: int) -> None:
        if not grab_ns <= done_ns <= out_ns:
            raise ValueError("timestamps must be ordered")
        with self._lock:
            self._samples.append((done_ns - grab_ns, out_ns - done_ns, out_ns - grab_ns))

    def percentile_ms(self, percentile: float) -> dict[str, float] | None:
        if not 0 < percentile <= 100:
            raise ValueError("percentile must be in (0, 100]")
        with self._lock:
            samples = tuple(self._samples)
        if not samples:
            return None
        index = ceil(percentile * len(samples) / 100) - 1
        names = ("tracking_ms", "pointer_ms", "software_ms")
        return {
            name: sorted(sample[i] for sample in samples)[index] / 1_000_000
            for i, name in enumerate(names)
        }

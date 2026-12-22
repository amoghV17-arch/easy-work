"""Lifecycle and timing for a frame source and hand tracker."""

from collections.abc import Callable
from typing import Protocol

from easywork.core.clock import Clock
from easywork.core.metrics import Metrics
from easywork.core.types import Frame, HandObservation


class FrameSource(Protocol):
    def read_latest(self, timeout_s: float) -> Frame | None: ...
    def close(self) -> None: ...


class HandTracker(Protocol):
    def process(self, frame: Frame) -> HandObservation | None: ...
    def close(self) -> None: ...


class Pipeline:
    def __init__(
        self, source: FrameSource, tracker: HandTracker, clock: Clock,
        on_hand: Callable[[HandObservation], None],
        on_frame: Callable[[Frame], None] | None = None,
    ) -> None:
        self.source = source
        self.tracker = tracker
        self.clock = clock
        self.on_hand = on_hand
        self.on_frame = on_frame
        self.metrics = Metrics()
        self.last_timestamps_ns: tuple[int, int, int] | None = None

    def process_one(self, timeout_s: float = 0.1) -> bool:
        frame = self.source.read_latest(timeout_s)
        if frame is None:
            return False
        if self.on_frame is not None:
            self.on_frame(frame)
        observation = self.tracker.process(frame)
        if observation is not None:
            self.on_hand(observation)
            out_ns = self.clock.now_ns()
            self.metrics.record(observation.t_grab_ns, observation.t_done_ns, out_ns)
            self.last_timestamps_ns = (observation.t_grab_ns, observation.t_done_ns, out_ns)
        return True

    def close(self) -> None:
        try:
            self.source.close()
        finally:
            self.tracker.close()

from threading import Event

import pytest

from easywork.core.clock import FakeClock
from easywork.core.types import Frame, HandObservation, Landmark
from easywork.runtime import EngineRuntime


class FakeSource:
    def __init__(self, fail: bool = False) -> None:
        self.error: str | None = None
        self.fail = fail
        self.closed = False
        self.read = Event()

    def open(self) -> None:
        if self.fail:
            raise RuntimeError("busy")

    def read_latest(self, timeout_s: float) -> Frame | None:
        if self.read.is_set():
            self.error = "disconnected"
            return None
        self.read.set()
        return Frame(1, 1, None)

    def close(self) -> None:
        self.closed = True


class FakeTracker:
    closed = False

    def process(self, frame: Frame) -> HandObservation | None:
        return HandObservation(1, 1, 2, "right", 1, (Landmark(0, 0, 0),) * 21)

    def close(self) -> None:
        self.closed = True


def test_runtime_releases_camera_and_tracker_after_failure() -> None:
    source, tracker = FakeSource(), FakeTracker()
    got_result = Event()
    runtime = EngineRuntime(lambda: source, lambda: tracker, FakeClock(3), lambda _: got_result.set())
    runtime.start()
    assert got_result.wait(2)
    runtime.stop()
    assert source.closed and tracker.closed


def test_failed_open_closes_tracker() -> None:
    tracker = FakeTracker()
    runtime = EngineRuntime(lambda: FakeSource(fail=True), lambda: tracker, FakeClock(), lambda _: None)
    with pytest.raises(RuntimeError, match="busy"):
        runtime.start()
    assert tracker.closed


def test_cleanup_failure_is_reported_and_prevents_restart() -> None:
    class FailingCloseSource(FakeSource):
        def close(self) -> None:
            self.closed = True
            raise RuntimeError("capture thread still running")

    source, tracker = FailingCloseSource(), FakeTracker()
    got_result = Event()
    runtime = EngineRuntime(lambda: source, lambda: tracker, FakeClock(3), lambda _: got_result.set())
    runtime.start()
    assert got_result.wait(2)
    with pytest.raises(RuntimeError, match="camera cleanup failed"):
        runtime.stop()
    assert tracker.closed
    with pytest.raises(RuntimeError, match="restart the engine"):
        runtime.start()


def test_worker_notifies_owner_when_capture_ends() -> None:
    source, tracker = FakeSource(), FakeTracker()
    stopped = Event()
    runtime = EngineRuntime(lambda: source, lambda: tracker, FakeClock(3), lambda _: None,
                            on_stopped=stopped.set)
    runtime.start()
    assert stopped.wait(2)
    runtime.stop()

from threading import Event
from time import perf_counter

from test_runtime import FakeSource

from easywork.core.clock import FakeClock
from easywork.core.types import HandObservation, Landmark
from easywork.platform.fake import FakeInjector
from easywork.recognition_worker import RecognitionWorker
from easywork.runtime import EngineRuntime


def open_hand() -> HandObservation:
    points = [Landmark(0, 0, 0) for _ in range(21)]
    points[5], points[9], points[17] = Landmark(1, 1, 0), Landmark(0, 1, 0), Landmark(-1, 1, 0)
    for middle, tip in ((6, 8), (10, 12), (14, 16), (18, 20)):
        points[middle], points[tip] = Landmark(1, 2, 0), Landmark(1, 4, 0)
    return HandObservation(1, 1, 2, "right", 1, tuple(points))


class SlowInjector(FakeInjector):
    def __init__(self) -> None:
        super().__init__()
        self.entered = Event()
        self.release = Event()

    def media_play_pause(self) -> None:
        self.entered.set()
        self.release.wait(2)
        super().media_play_pause()


def test_slow_action_does_not_block_tracking_submissions() -> None:
    injector = SlowInjector()
    worker = RecognitionWorker(injector, min_frames=1)
    try:
        worker.set_enabled(True)
        worker.submit(open_hand())
        assert injector.entered.wait(1)
        start = perf_counter()
        worker.submit(open_hand())
        assert perf_counter() - start < 0.25
    finally:
        injector.release.set()
        worker.close()
    assert injector.events == [("media.play_pause",)]


def test_fake_frame_to_recognizer_binding_and_fake_action() -> None:
    class OpenHandTracker:
        def process(self, frame: object) -> HandObservation | None:
            return open_hand()

        def close(self) -> None:
            pass

    injector = SlowInjector()
    injector.release.set()
    recognition = RecognitionWorker(injector, min_frames=1)
    source = FakeSource()
    runtime = EngineRuntime(lambda: source, OpenHandTracker, FakeClock(3), recognition.submit)
    try:
        recognition.set_enabled(True)
        runtime.start()
        assert injector.entered.wait(2)
    finally:
        runtime.stop()
        recognition.close()
    assert injector.events == [("media.play_pause",)]

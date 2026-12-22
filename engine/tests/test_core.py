from threading import Event, Thread

import pytest

from easywork.capture.mailbox import LatestFrameMailbox
from easywork.core.clock import FakeClock
from easywork.core.metrics import Metrics
from easywork.core.types import HandObservation, Landmark


def test_mailbox_keeps_only_latest_and_consumes_it() -> None:
    mailbox: LatestFrameMailbox[int] = LatestFrameMailbox()
    mailbox.put(1)
    mailbox.put(2)
    assert mailbox.take(0) == 2
    assert mailbox.take(0) is None


def test_close_wakes_waiter_and_rejects_new_frames() -> None:
    mailbox: LatestFrameMailbox[int] = LatestFrameMailbox()
    ready = Event()
    received: list[int | None] = []

    def consume() -> None:
        ready.set()
        received.append(mailbox.take())

    thread = Thread(target=consume)
    thread.start()
    assert ready.wait(1)
    mailbox.close()
    thread.join(1)
    assert not thread.is_alive()
    assert received == [None]
    with pytest.raises(RuntimeError):
        mailbox.put(1)


def test_metrics_percentiles_are_bounded_and_ordered() -> None:
    metrics = Metrics(capacity=2)
    assert metrics.percentile_ms(95) is None
    metrics.record(0, 100_000_000, 101_000_000)
    metrics.record(0, 10_000_000, 12_000_000)
    metrics.record(0, 20_000_000, 23_000_000)
    assert metrics.percentile_ms(95) == {
        "tracking_ms": 20,
        "pointer_ms": 3,
        "software_ms": 23,
    }
    with pytest.raises(ValueError):
        metrics.record(1, 0, 2)


def test_fake_clock_and_observation_validation() -> None:
    clock = FakeClock()
    clock.advance_to(5)
    assert clock.now_ns() == 5
    with pytest.raises(ValueError):
        clock.advance_to(4)
    points = (Landmark(0, 0, 0),) * 21
    assert HandObservation(1, 1, 2, "right", 1, points).landmarks == points
    with pytest.raises(ValueError):
        HandObservation(1, 1, 2, "right", 1, points[:-1])

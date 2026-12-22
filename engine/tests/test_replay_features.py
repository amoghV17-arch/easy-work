from io import StringIO
from pathlib import Path

import pytest

from easywork.core.clock import FakeClock
from easywork.core.types import HandObservation, Landmark
from easywork.features import compute_features
from easywork.replay import replay, write_observation
from easywork.tools.record import recording_path


def observation() -> HandObservation:
    points = tuple(Landmark(float(i), float(i % 3), 0) for i in range(21))
    return HandObservation(1, 10, 20, "right", 0.9, points)


def test_landmark_recording_replays_without_images() -> None:
    stream = StringIO()
    original = observation()
    write_observation(stream, original)
    assert "image" not in stream.getvalue()
    clock = FakeClock()
    assert list(replay(stream.getvalue().splitlines(), clock)) == [original]
    assert clock.now_ns() == 20


def test_feature_ratios_do_not_change_when_hand_is_scaled() -> None:
    original = observation()
    scaled = HandObservation(
        1, 10, 20, "right", 0.9,
        tuple(Landmark(p.x * 2, p.y * 2, p.z * 2) for p in original.landmarks),
    )
    assert compute_features(original).pinch_ratios == pytest.approx(
        compute_features(scaled).pinch_ratios
    )


def test_degenerate_hand_is_rejected() -> None:
    obs = HandObservation(1, 0, 1, "right", 1, (Landmark(0, 0, 0),) * 21)
    with pytest.raises(ValueError, match="palm"):
        compute_features(obs)


def test_default_recording_name_uses_ignored_directory() -> None:
    assert recording_path(Path("session")) == Path("recordings/session.jsonl")
    assert recording_path(Path("custom/file.jsonl")) == Path("custom/file.jsonl")

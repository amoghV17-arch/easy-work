import hashlib
import json
from pathlib import Path

import pytest

from easywork.core.clock import FakeClock
from easywork.core.types import Frame, HandObservation, Landmark
from easywork.pipeline import Pipeline
from easywork.tracking.model import verify_model


class Source:
    closed = False

    def read_latest(self, timeout_s: float) -> Frame | None:
        return Frame(1, 1, object())

    def close(self) -> None:
        self.closed = True
        raise RuntimeError("source failed")


class Tracker:
    closed = False

    def process(self, frame: Frame) -> HandObservation | None:
        return HandObservation(frame.seq, 1, 2, "right", 1, (Landmark(0, 0, 0),) * 21)

    def close(self) -> None:
        self.closed = True


def test_pipeline_records_timestamps_and_closes_tracker_on_source_error() -> None:
    source, tracker = Source(), Tracker()
    observations: list[HandObservation] = []
    pipeline = Pipeline(source, tracker, FakeClock(3), observations.append)
    assert pipeline.process_one()
    assert len(observations) == 1
    assert pipeline.metrics.percentile_ms(95) == {
        "tracking_ms": 0.000001, "pointer_ms": 0.000001, "software_ms": 0.000002,
    }
    with pytest.raises(RuntimeError, match="source failed"):
        pipeline.close()
    assert source.closed and tracker.closed


def test_model_hash_is_checked(tmp_path: Path) -> None:
    model = tmp_path / "hand.task"
    model.write_bytes(b"model")
    lock = tmp_path / "lock.json"
    lock.write_text(json.dumps({"models": {"hand.task": {
        "sha256": hashlib.sha256(b"model").hexdigest(),
    }}}), encoding="utf-8")
    verify_model(model, lock)
    model.write_bytes(b"modified")
    with pytest.raises(ValueError, match="hash mismatch"):
        verify_model(model, lock)

"""Read and write landmark-only sessions for repeatable offline tests."""

import json
from collections.abc import Iterable, Iterator
from dataclasses import asdict
from typing import IO, Any, Literal, cast

from easywork.core.clock import FakeClock
from easywork.core.types import HandObservation, Landmark


def write_observation(stream: IO[str], observation: HandObservation) -> None:
    stream.write(json.dumps(asdict(observation), separators=(",", ":"), allow_nan=False) + "\n")


def read_observations(lines: Iterable[str]) -> Iterator[HandObservation]:
    previous = -1
    for line in lines:
        raw: dict[str, Any] = json.loads(line)
        points = tuple(Landmark(**point) for point in raw["landmarks"])
        world = raw.get("world")
        hand = raw["handedness"]
        if hand not in ("left", "right"):
            raise ValueError("invalid handedness")
        obs = HandObservation(
            seq=raw["seq"], t_grab_ns=raw["t_grab_ns"], t_done_ns=raw["t_done_ns"],
            handedness=cast(Literal["left", "right"], hand), score=raw["score"],
            landmarks=points,
            world=tuple(Landmark(**point) for point in world) if world is not None else None,
        )
        if obs.t_done_ns < previous:
            raise ValueError("session timestamps must be ordered")
        previous = obs.t_done_ns
        yield obs


def replay(lines: Iterable[str], clock: FakeClock) -> Iterator[HandObservation]:
    for observation in read_observations(lines):
        clock.advance_to(observation.t_done_ns)
        yield observation

"""Values exchanged within the engine; timestamps use monotonic nanoseconds."""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True, slots=True)
class Frame:
    seq: int
    t_grab_ns: int
    image: object  # OpenCV frames are BGR; converted to RGB at the tracker boundary.


@dataclass(frozen=True, slots=True)
class Landmark:
    x: float
    y: float
    z: float


@dataclass(frozen=True, slots=True)
class HandObservation:
    seq: int
    t_grab_ns: int
    t_done_ns: int
    handedness: Literal["left", "right"]
    score: float
    landmarks: tuple[Landmark, ...]
    world: tuple[Landmark, ...] | None = None

    def __post_init__(self) -> None:
        if len(self.landmarks) != 21 or (self.world is not None and len(self.world) != 21):
            raise ValueError("hand observations require 21 landmarks")
        if self.t_done_ns < self.t_grab_ns:
            raise ValueError("tracking cannot finish before capture")
        if not 0 <= self.score <= 1:
            raise ValueError("confidence must be between 0 and 1")

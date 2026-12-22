"""Geometry derived from a hand observation."""

from dataclasses import dataclass
from math import dist

from easywork.core.types import HandObservation, Landmark


def distance(a: Landmark, b: Landmark) -> float:
    return dist((a.x, a.y, a.z), (b.x, b.y, b.z))


@dataclass(frozen=True, slots=True)
class HandFeatures:
    palm_size: float
    pinch_ratios: tuple[float, float, float]
    finger_extensions: tuple[float, float, float, float, float]


def compute_features(observation: HandObservation) -> HandFeatures:
    p = observation.landmarks
    palm = (distance(p[0], p[9]) + distance(p[5], p[17])) / 2
    if palm <= 1e-9:
        raise ValueError("palm size is too small")
    ratios = tuple(distance(p[4], p[i]) / palm for i in (8, 12, 16))
    extensions = tuple(
        distance(p[0], p[tip]) / max(distance(p[0], p[middle]), 1e-9)
        for tip, middle in ((4, 2), (8, 6), (12, 10), (16, 14), (20, 18))
    )
    return HandFeatures(palm, (ratios[0], ratios[1], ratios[2]), tuple5(extensions))


def tuple5(values: tuple[float, ...]) -> tuple[float, float, float, float, float]:
    return values[0], values[1], values[2], values[3], values[4]

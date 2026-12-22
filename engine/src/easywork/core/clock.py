"""Monotonic clocks for live processing and deterministic replay."""

from dataclasses import dataclass
from time import perf_counter_ns
from typing import Protocol


class Clock(Protocol):
    def now_ns(self) -> int: ...


class SystemClock:
    def now_ns(self) -> int:
        return perf_counter_ns()


@dataclass(slots=True)
class FakeClock:
    time_ns: int = 0

    def now_ns(self) -> int:
        return self.time_ns

    def advance_to(self, time_ns: int) -> None:
        if time_ns < self.time_ns:
            raise ValueError("clock cannot move backwards")
        self.time_ns = time_ns

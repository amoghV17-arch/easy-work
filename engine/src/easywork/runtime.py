"""Own the capture and tracking worker for a gesture-mode session."""

from collections.abc import Callable
from threading import Event, Lock, Thread
from typing import Protocol

from easywork.core.clock import Clock
from easywork.core.types import Frame, HandObservation
from easywork.pipeline import Pipeline


class Source(Protocol):
    error: str | None

    def open(self) -> None: ...
    def read_latest(self, timeout_s: float) -> Frame | None: ...
    def close(self) -> None: ...


class Tracker(Protocol):
    def process(self, frame: Frame) -> HandObservation | None: ...
    def close(self) -> None: ...


class EngineRuntime:
    def __init__(
        self,
        source_factory: Callable[[], Source],
        tracker_factory: Callable[[], Tracker],
        clock: Clock,
        on_hand: Callable[[HandObservation], None],
        on_frame: Callable[[Frame], None] | None = None,
        on_stopped: Callable[[], None] | None = None,
    ) -> None:
        self._source_factory = source_factory
        self._tracker_factory = tracker_factory
        self._clock = clock
        self._on_hand = on_hand
        self._on_frame = on_frame
        self._on_stopped = on_stopped
        self._lock = Lock()
        self._stop = Event()
        self._worker: Thread | None = None
        self._pipeline: Pipeline | None = None
        self._error: str | None = None
        self._cleanup_error: str | None = None
        self._processed = 0

    def start(self) -> None:
        with self._lock:
            if self._worker is not None and self._worker.is_alive():
                raise RuntimeError("gesture mode is already running")
            if self._cleanup_error is not None:
                raise RuntimeError("previous camera cleanup failed; restart the engine")
            tracker = self._tracker_factory()
            source: Source | None = None
            try:
                source = self._source_factory()
                source.open()
            except Exception:
                try:
                    if source is not None:
                        source.close()
                finally:
                    tracker.close()
                raise
            self._pipeline = Pipeline(source, tracker, self._clock, self._on_hand, self._on_frame)
            self._stop.clear()
            self._error = None
            self._processed = 0
            self._worker = Thread(target=self._run, args=(source,), name="hand-tracker", daemon=True)
            self._worker.start()

    def _run(self, source: Source) -> None:
        pipeline = self._pipeline
        assert pipeline is not None
        try:
            while not self._stop.is_set():
                if pipeline.process_one():
                    self._processed += 1
                if source.error:
                    raise RuntimeError(source.error)
        except Exception as exc:  # noqa: BLE001 - report worker failures and close both resources
            self._error = str(exc)
        finally:
            try:
                pipeline.close()
            except Exception as exc:  # noqa: BLE001 - cleanup failures must reach diagnostics
                self._cleanup_error = str(exc)
                self._error = self._error or str(exc)
            if self._on_stopped is not None:
                try:
                    self._on_stopped()
                except Exception as exc:  # noqa: BLE001 - lifecycle errors must reach diagnostics
                    self._error = self._error or str(exc)

    def stop(self) -> None:
        with self._lock:
            self._stop.set()
            worker = self._worker
        if worker is not None:
            worker.join(timeout=5)
            if worker.is_alive():
                raise RuntimeError("tracking worker did not stop")
        if self._cleanup_error is not None:
            raise RuntimeError(f"camera cleanup failed: {self._cleanup_error}")

    def diagnostics(self) -> dict[str, object]:
        worker = self._worker
        pipeline = self._pipeline
        return {
            "running": worker is not None and worker.is_alive(),
            "error": self._error,
            "processed_frames": self._processed,
            "callback_latency_p95": pipeline.metrics.percentile_ms(95) if pipeline else None,
            "last_timestamps_ns": pipeline.last_timestamps_ns if pipeline else None,
        }

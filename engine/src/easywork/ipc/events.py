"""Bounded, nonblocking event queue for slow or disconnected shell pipes."""

from queue import Empty, Full, Queue
from threading import Event as ThreadEvent
from threading import Lock, Thread
from typing import IO

from easywork.ipc.models import Event, Response


class EventWriter:
    def __init__(self, stream: IO[str], capacity: int = 2) -> None:
        self._stream = stream
        self._queue: Queue[tuple[int, Event]] = Queue(maxsize=capacity)
        self._lock = Lock()
        self._state_lock = Lock()
        self._preview_epoch = 0
        self._preview_enabled = False
        self._stop = ThreadEvent()
        self._thread = Thread(target=self._run, name="ipc-events", daemon=True)
        self._thread.start()

    def publish(self, event: Event) -> bool:
        if self._stop.is_set():
            return False
        with self._state_lock:
            if event.event == "preview.frame" and not self._preview_enabled:
                return False
            epoch = self._preview_epoch
        try:
            self._queue.put_nowait((epoch, event))
            return True
        except Full:
            return False

    def response(self, response: Response) -> None:
        self._write(response.model_dump_json(exclude_none=True))

    def set_preview_enabled(self, enabled: bool) -> None:
        with self._lock, self._state_lock:
            self._preview_epoch += 1
            self._preview_enabled = enabled

    def _write(self, line: str) -> None:
        with self._lock:
            self._stream.write(line + "\n")
            self._stream.flush()

    def _run(self) -> None:
        while not self._stop.is_set():
            try:
                epoch, event = self._queue.get(timeout=0.1)
            except Empty:
                continue
            try:
                with self._lock:
                    with self._state_lock:
                        if event.event == "preview.frame" and (
                            not self._preview_enabled or epoch != self._preview_epoch
                        ):
                            continue
                    self._stream.write(event.model_dump_json() + "\n")
                    self._stream.flush()
            except (OSError, ValueError):
                self._stop.set()

    def close(self) -> None:
        self._stop.set()
        self._thread.join(timeout=0.5)

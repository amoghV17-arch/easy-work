"""Thread-safe, single-slot exchange that drops stale frames."""

from threading import Condition


class LatestFrameMailbox[T]:
    def __init__(self) -> None:
        self._condition = Condition()
        self._item: T | None = None
        self._closed = False

    def put(self, item: T) -> None:
        with self._condition:
            if self._closed:
                raise RuntimeError("mailbox is closed")
            self._item = item
            self._condition.notify()

    def take(self, timeout_s: float | None = None) -> T | None:
        with self._condition:
            self._condition.wait_for(lambda: self._item is not None or self._closed, timeout_s)
            item, self._item = self._item, None
            return item

    def close(self) -> None:
        with self._condition:
            self._closed = True
            self._item = None
            self._condition.notify_all()

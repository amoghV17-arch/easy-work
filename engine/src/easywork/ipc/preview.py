"""Create bounded, in-memory previews away from the tracker thread."""

import base64
from collections.abc import Callable
from threading import Event, Lock, Thread
from typing import Any, cast

import cv2

from easywork.capture.mailbox import LatestFrameMailbox
from easywork.core.types import Frame
from easywork.ipc.models import Event as ProtocolEvent
from easywork.ipc.models import PreviewFrameData


def encode_preview(frame: Frame) -> str:
    image = cast(Any, frame.image)
    height, width = image.shape[:2]
    scale = min(1.0, 320 / width)
    small = cv2.resize(image, (max(1, round(width * scale)), max(1, round(height * scale))))
    ok, encoded = cv2.imencode(".jpg", small, [cv2.IMWRITE_JPEG_QUALITY, 65])
    if not ok:
        raise ValueError("preview encoding failed")
    return base64.b64encode(encoded.tobytes()).decode("ascii")


class Preview:
    def __init__(
        self, publish: Callable[[ProtocolEvent], object],
        encode: Callable[[Frame], str] = encode_preview,
        set_enabled: Callable[[bool], None] = lambda _: None,
    ) -> None:
        self._publish = publish
        self._encode = encode
        self._set_enabled = set_enabled
        self._state_lock = Lock()
        self._frames: LatestFrameMailbox[Frame] = LatestFrameMailbox()
        self._subscribed = Event()
        self._stop = Event()
        self._thread = Thread(target=self._run, name="preview-encoder", daemon=True)
        self._thread.start()

    def subscribe(self) -> None:
        with self._state_lock:
            self._set_enabled(True)
            self._subscribed.set()

    def unsubscribe(self) -> None:
        with self._state_lock:
            self._subscribed.clear()
            self._set_enabled(False)

    def submit(self, frame: Frame) -> None:
        if self._subscribed.is_set() and not self._stop.is_set():
            try:
                self._frames.put(frame)
            except RuntimeError:
                pass  # Closing the preview can race with capture.

    def _run(self) -> None:
        while not self._stop.is_set():
            frame = self._frames.take(0.1)
            if frame is None or not self._subscribed.is_set():
                continue
            try:
                image = self._encode(frame)
            except (ValueError, cv2.error):
                continue
            with self._state_lock:
                if self._subscribed.is_set() and not self._stop.is_set():
                    data = PreviewFrameData(seq=frame.seq, jpeg_base64=image)
                    self._publish(ProtocolEvent(event="preview.frame", data=data.model_dump()))
            self._stop.wait(0.2)

    def close(self) -> None:
        self._stop.set()
        self._frames.close()
        self._thread.join(timeout=1)

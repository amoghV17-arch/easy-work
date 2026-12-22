import base64
from io import StringIO
from threading import Event

import cv2
import numpy as np

from easywork.core.types import Frame
from easywork.ipc.events import EventWriter
from easywork.ipc.models import Event as ProtocolEvent
from easywork.ipc.preview import Preview, encode_preview


def test_real_preview_is_downscaled_jpeg_in_memory() -> None:
    image = np.zeros((480, 640, 3), dtype=np.uint8)
    encoded = encode_preview(Frame(1, 1, image))
    jpeg = np.frombuffer(base64.b64decode(encoded), dtype=np.uint8)
    decoded = cv2.imdecode(jpeg, cv2.IMREAD_COLOR)
    assert decoded.shape == (240, 320, 3)


def test_preview_only_encodes_subscribed_frames() -> None:
    received: list[ProtocolEvent] = []
    ready = Event()

    def publish(event: ProtocolEvent) -> None:
        received.append(event)
        ready.set()

    preview = Preview(publish, lambda frame: f"encoded-{frame.seq}")
    try:
        preview.submit(Frame(1, 1, None))
        assert not ready.wait(0.1)
        preview.subscribe()
        preview.submit(Frame(2, 2, None))
        assert ready.wait(1)
        assert received[0].data == {"seq": 2, "jpeg_base64": "encoded-2"}
        preview.unsubscribe()
        ready.clear()
        preview.submit(Frame(3, 3, None))
        assert not ready.wait(0.3)
    finally:
        preview.close()


class BlockingStream(StringIO):
    def __init__(self) -> None:
        super().__init__()
        self.entered = Event()
        self.release_write = Event()

    def write(self, value: str) -> int:
        self.entered.set()
        self.release_write.wait(2)
        return super().write(value)


def test_slow_output_drops_events_instead_of_blocking_producer() -> None:
    stream = BlockingStream()
    writer = EventWriter(stream, capacity=1)
    writer.set_preview_enabled(True)
    event = ProtocolEvent(event="preview.frame", data={})
    try:
        assert writer.publish(event)
        assert stream.entered.wait(1)
        assert writer.publish(event)
        assert not writer.publish(event)
    finally:
        stream.release_write.set()
        writer.close()

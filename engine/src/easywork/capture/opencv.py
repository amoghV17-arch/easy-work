"""OpenCV camera source. Opening a device is always an explicit operation."""

from threading import Event, Thread

import cv2

from easywork.capture.mailbox import LatestFrameMailbox
from easywork.core.clock import Clock
from easywork.core.types import Frame


class CameraSource:
    def __init__(self, clock: Clock) -> None:
        self._clock = clock
        self._mailbox: LatestFrameMailbox[Frame] = LatestFrameMailbox()
        self._stop = Event()
        self._camera: cv2.VideoCapture | None = None
        self._thread: Thread | None = None
        self.error: str | None = None

    def open(self, device: int = 0, width: int = 640, height: int = 480) -> None:
        if self._camera is not None or self._stop.is_set():
            raise RuntimeError("camera source already opened or closed")
        camera = cv2.VideoCapture(device, cv2.CAP_MSMF)
        if not camera.isOpened():
            camera.release()
            raise RuntimeError("could not open camera")
        try:
            camera.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            camera.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        except Exception:
            camera.release()
            raise
        self._camera = camera
        self._thread = Thread(target=self._capture, name="camera-capture", daemon=True)
        try:
            self._thread.start()
        except Exception:
            self._thread = None
            self._camera = None
            camera.release()
            self._stop.set()
            self._mailbox.close()
            raise

    def _capture(self) -> None:
        camera = self._camera
        if camera is None:
            return
        seq = 0
        try:
            while not self._stop.is_set():
                ok, image = camera.read()
                if not ok:
                    if not self._stop.is_set():
                        self.error = "camera read failed"
                    break
                frame = Frame(seq, self._clock.now_ns(), image)
                if self._stop.is_set():
                    break
                try:
                    self._mailbox.put(frame)
                except RuntimeError:
                    break
                seq += 1
        except Exception as exc:  # noqa: BLE001 - propagate device errors to the owner
            if not self._stop.is_set():
                self.error = f"camera read failed: {exc}"
        finally:
            camera.release()
            self._mailbox.close()

    def read_latest(self, timeout_s: float) -> Frame | None:
        return self._mailbox.take(timeout_s)

    def close(self) -> None:
        self._stop.set()
        self._mailbox.close()
        if self._thread is not None:
            self._thread.join(timeout=2)
            if self._thread.is_alive():
                raise RuntimeError("camera capture did not stop")

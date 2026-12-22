from threading import Event

import pytest

from easywork.capture import opencv
from easywork.core.clock import FakeClock


class FakeCamera:
    def __init__(self, opened: bool = True) -> None:
        self.opened = opened
        self.released = Event()
        self.read_called = Event()

    def isOpened(self) -> bool:
        return self.opened

    def set(self, prop: int, value: int) -> bool:
        return True

    def read(self) -> tuple[bool, object]:
        self.read_called.set()
        return False, None

    def release(self) -> None:
        self.released.set()


def test_camera_read_failure_closes_device(monkeypatch: pytest.MonkeyPatch) -> None:
    camera = FakeCamera()
    monkeypatch.setattr(opencv.cv2, "VideoCapture", lambda *_: camera)
    source = opencv.CameraSource(FakeClock())
    source.open()
    assert camera.read_called.wait(1)
    assert camera.released.wait(1)
    source.close()
    assert source.error == "camera read failed"


def test_failed_open_releases_device(monkeypatch: pytest.MonkeyPatch) -> None:
    camera = FakeCamera(opened=False)
    monkeypatch.setattr(opencv.cv2, "VideoCapture", lambda *_: camera)
    source = opencv.CameraSource(FakeClock())
    with pytest.raises(RuntimeError, match="could not open"):
        source.open()
    assert camera.released.is_set()


def test_camera_exception_reports_error_and_releases(monkeypatch: pytest.MonkeyPatch) -> None:
    class BrokenCamera(FakeCamera):
        def read(self) -> tuple[bool, object]:
            raise OSError("device disconnected")

    camera = BrokenCamera()
    monkeypatch.setattr(opencv.cv2, "VideoCapture", lambda *_: camera)
    source = opencv.CameraSource(FakeClock())
    source.open()
    assert camera.released.wait(1)
    source.close()
    assert source.error == "camera read failed: device disconnected"


def test_thread_start_failure_releases_open_camera(monkeypatch: pytest.MonkeyPatch) -> None:
    class BrokenThread:
        def __init__(self, **kwargs: object) -> None:
            pass

        def start(self) -> None:
            raise RuntimeError("thread could not start")

    camera = FakeCamera()
    monkeypatch.setattr(opencv.cv2, "VideoCapture", lambda *_: camera)
    monkeypatch.setattr(opencv, "Thread", BrokenThread)
    source = opencv.CameraSource(FakeClock())
    with pytest.raises(RuntimeError, match="thread could not start"):
        source.open()
    assert camera.released.is_set()
    source.close()

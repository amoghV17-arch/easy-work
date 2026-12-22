import argparse
import sys
from pathlib import Path

from easywork.capture.devices import list_devices
from easywork.capture.opencv import CameraSource
from easywork.core.clock import SystemClock
from easywork.ipc.events import EventWriter
from easywork.ipc.models import (
    CameraListResult,
    DiagnosticsResult,
    GestureModeResult,
    HelloResult,
    PreviewResult,
)
from easywork.ipc.preview import Preview
from easywork.ipc.server import Handler, serve
from easywork.platform.fake import FakeInjector
from easywork.platform.windows import WindowsInjector
from easywork.recognition_worker import RecognitionWorker
from easywork.runtime import EngineRuntime
from easywork.tracking.mediapipe import MediaPipeTracker


def make_handlers(
    runtime: EngineRuntime, preview: Preview | None = None,
    recognition: RecognitionWorker | None = None,
) -> dict[str, Handler]:
    def start(params: dict[str, object]) -> dict[str, object]:
        if params:
            raise ValueError("gesture_mode.start takes no parameters")
        if runtime.diagnostics()["running"]:
            raise RuntimeError("gesture mode is already running")
        if recognition is not None:
            recognition.set_enabled(True)
        try:
            runtime.start()
        except Exception:
            if recognition is not None:
                recognition.set_enabled(False)
            raise
        return GestureModeResult(running=True).model_dump()

    def stop(params: dict[str, object]) -> dict[str, object]:
        if params:
            raise ValueError("gesture_mode.stop takes no parameters")
        if recognition is not None:
            recognition.set_enabled(False)
        runtime.stop()
        return GestureModeResult(running=False).model_dump()

    def hello(params: dict[str, object]) -> dict[str, object]:
        if params:
            raise ValueError("engine.hello takes no parameters")
        capabilities = [
            "engine.hello", "gesture_mode.start", "gesture_mode.stop", "diagnostics.get",
            "camera.list",
        ]
        if preview is not None:
            capabilities.extend(("preview.subscribe", "preview.unsubscribe"))
        return HelloResult(protocol=1, version="0.1.0", capabilities=capabilities).model_dump()

    def diagnostics(params: dict[str, object]) -> dict[str, object]:
        if params:
            raise ValueError("diagnostics.get takes no parameters")
        result = runtime.diagnostics()
        if recognition is not None:
            result["recognition"] = recognition.diagnostics()
        return DiagnosticsResult.model_validate(result).model_dump(exclude_unset=True)

    def cameras(params: dict[str, object]) -> dict[str, object]:
        if params:
            raise ValueError("camera.list takes no parameters")
        return CameraListResult.model_validate({
            "devices": list_devices(),
            "note": "Windows PnP candidates; these identifiers are not OpenCV camera indices.",
        }).model_dump()

    handlers: dict[str, Handler] = {
        "engine.hello": hello,
        "gesture_mode.start": start,
        "gesture_mode.stop": stop,
        "diagnostics.get": diagnostics,
        "camera.list": cameras,
    }
    if preview is not None:
        def subscribe(params: dict[str, object]) -> dict[str, object]:
            if params:
                raise ValueError("preview.subscribe takes no parameters")
            preview.subscribe()
            return PreviewResult(subscribed=True).model_dump()

        def unsubscribe(params: dict[str, object]) -> dict[str, object]:
            if params:
                raise ValueError("preview.unsubscribe takes no parameters")
            preview.unsubscribe()
            return PreviewResult(subscribed=False).model_dump()

        handlers["preview.subscribe"] = subscribe
        handlers["preview.unsubscribe"] = unsubscribe
    return handlers


def main() -> None:
    parser = argparse.ArgumentParser(description="EASY-WORK engine")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--stdio", action="store_true")
    mode.add_argument("--check-model", action="store_true", help="load and close the model without a camera")
    model_root = Path(getattr(sys, "_MEIPASS", Path.cwd()))
    parser.add_argument("--models-dir", type=Path, default=model_root / "models")
    parser.add_argument(
        "--enable-actions", action="store_true",
        help="allow the experimental open-palm binding to send media play/pause",
    )
    args = parser.parse_args()
    clock = SystemClock()
    if args.check_model:
        tracker = MediaPipeTracker(
            args.models_dir / "hand_landmarker.task", args.models_dir / "models.lock.json", clock
        )
        tracker.close()
        print("Hand model verified and loaded.")
        return
    writer = EventWriter(sys.stdout)
    preview = Preview(writer.publish, set_enabled=writer.set_preview_enabled)
    recognition = RecognitionWorker(WindowsInjector() if args.enable_actions else FakeInjector())
    runtime = EngineRuntime(
        lambda: CameraSource(clock),
        lambda: MediaPipeTracker(
            args.models_dir / "hand_landmarker.task", args.models_dir / "models.lock.json", clock
        ),
        clock,
        recognition.submit,
        preview.submit,
        lambda: recognition.set_enabled(False),
    )
    try:
        serve(sys.stdin, sys.stdout, make_handlers(runtime, preview, recognition), writer)
    finally:
        try:
            recognition.set_enabled(False)
            runtime.stop()
        finally:
            recognition.close()
            preview.close()
            writer.close()


if __name__ == "__main__":
    main()

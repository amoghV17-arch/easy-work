from io import StringIO

import pytest
from test_runtime import FakeSource, FakeTracker

import easywork.app.__main__ as app
from easywork.app.__main__ import make_handlers
from easywork.core.clock import FakeClock
from easywork.ipc.models import CameraListResult, GestureModeResult, Response
from easywork.ipc.server import serve
from easywork.runtime import EngineRuntime


def test_protocol_start_diagnostics_and_stop_with_fake_devices() -> None:
    source, tracker = FakeSource(), FakeTracker()
    runtime = EngineRuntime(lambda: source, lambda: tracker, FakeClock(3), lambda _: None)
    requests = StringIO(
        '{"v":1,"type":"req","id":"1","method":"gesture_mode.start"}\n'
        '{"v":1,"type":"req","id":"2","method":"diagnostics.get"}\n'
        '{"v":1,"type":"req","id":"3","method":"gesture_mode.stop"}\n'
    )
    output = StringIO()
    try:
        serve(requests, output, make_handlers(runtime))
    finally:
        runtime.stop()
    replies = [Response.model_validate_json(line) for line in output.getvalue().splitlines()]
    assert [reply.id for reply in replies] == ["1", "2", "3"]
    assert all(reply.ok for reply in replies)
    assert GestureModeResult.model_validate(replies[0].result).running
    assert not GestureModeResult.model_validate(replies[2].result).running
    assert source.closed and tracker.closed


def test_stdin_close_cleanup_releases_fake_camera() -> None:
    source, tracker = FakeSource(), FakeTracker()
    runtime = EngineRuntime(lambda: source, lambda: tracker, FakeClock(3), lambda _: None)
    requests = StringIO('{"v":1,"type":"req","id":"1","method":"gesture_mode.start"}\n')
    try:
        serve(requests, StringIO(), make_handlers(runtime))
    finally:
        runtime.stop()
    assert source.closed and tracker.closed


def test_camera_list_protocol_uses_device_metadata_only(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(app, "list_devices", lambda: [{
        "name": "Fake camera", "instance_id": "fake", "device_class": "Camera",
    }])
    runtime = EngineRuntime(lambda: FakeSource(), FakeTracker, FakeClock(), lambda _: None)
    result = make_handlers(runtime)["camera.list"]({})
    assert CameraListResult.model_validate(result).devices[0].name == "Fake camera"

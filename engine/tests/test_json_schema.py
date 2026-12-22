"""Validate live protocol messages against the generated JSON Schemas."""

import json
from io import StringIO
from pathlib import Path
from threading import Event

import pytest
from jsonschema import Draft202012Validator
from test_runtime import FakeSource, FakeTracker

import easywork.app.__main__ as app
from easywork.core.clock import FakeClock
from easywork.ipc.models import Event as ProtocolEvent
from easywork.ipc.preview import Preview
from easywork.ipc.server import serve
from easywork.runtime import EngineRuntime

SCHEMAS = Path(__file__).resolve().parents[2] / "contracts" / "schema"


def validate_schema(name: str, value: object) -> None:
    schema = json.loads((SCHEMAS / f"{name}.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(value)


def test_protocol_messages_match_generated_schemas(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(app, "list_devices", lambda: [{
        "name": "Fake camera", "instance_id": "fake", "device_class": "Camera",
    }])
    ready = Event()
    events: list[ProtocolEvent] = []

    def publish(event: ProtocolEvent) -> None:
        events.append(event)
        ready.set()

    preview = Preview(publish, lambda _: "fake-jpeg")
    runtime = EngineRuntime(lambda: FakeSource(), FakeTracker, FakeClock(3), lambda _: None,
                            preview.submit)
    handlers = app.make_handlers(runtime, preview)
    output = StringIO()

    def send(methods: list[str]) -> None:
        messages = [{"v": 1, "type": "req", "id": method, "method": method, "params": {}}
                    for method in methods]
        for message in messages:
            validate_schema("Request", message)
            validate_schema("EmptyParams", message["params"])
        serve(StringIO("".join(json.dumps(message) + "\n" for message in messages)),
              output, handlers)

    try:
        send(["engine.hello", "camera.list", "preview.subscribe", "gesture_mode.start"])
        assert ready.wait(2)
        send(["diagnostics.get", "preview.unsubscribe", "gesture_mode.stop", "unknown.method"])
    finally:
        runtime.stop()
        preview.close()

    result_schemas = {
        "engine.hello": "HelloResult", "camera.list": "CameraListResult",
        "preview.subscribe": "PreviewResult", "preview.unsubscribe": "PreviewResult",
        "gesture_mode.start": "GestureModeResult", "gesture_mode.stop": "GestureModeResult",
        "diagnostics.get": "DiagnosticsResult",
    }
    for line in output.getvalue().splitlines():
        response = json.loads(line)
        validate_schema("Response", response)
        if response["id"] == "unknown.method":
            assert not response["ok"] and response["error"]["code"] == "unknown_method"
        else:
            assert response["ok"]
            validate_schema(result_schemas[response["id"]], response["result"])
    for event in events:
        data = event.model_dump(mode="json")
        validate_schema("Event", data)
        validate_schema("PreviewFrameData", data["data"])

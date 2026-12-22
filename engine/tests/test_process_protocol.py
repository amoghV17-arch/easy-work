"""Exercise the actual stdio process without opening a camera."""

import json
import subprocess
import sys
from pathlib import Path


def request(request_id: str, method: str) -> str:
    return json.dumps({"v": 1, "type": "req", "id": request_id, "method": method}) + "\n"


def test_real_process_handles_stdio_and_missing_model(tmp_path: Path) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "easywork.app", "--stdio", "--models-dir", str(tmp_path)],
        input=(request("hello", "engine.hello")
               + request("preview", "preview.subscribe")
               + request("start", "gesture_mode.start")
               + request("stop", "gesture_mode.stop")),
        text=True, capture_output=True, timeout=45, check=False,
    )
    assert result.returncode == 0, result.stderr
    replies = [json.loads(line) for line in result.stdout.splitlines()]
    assert [reply["id"] for reply in replies] == ["hello", "preview", "start", "stop"]
    assert replies[0]["ok"] and replies[1]["ok"]
    assert not replies[2]["ok"] and replies[2]["error"]["code"] == "operation_failed"
    assert replies[3]["ok"]

"""Manual camera lifecycle check. No real mouse, keyboard or media input is sent."""

import argparse
import json
import queue
import subprocess
import sys
import threading
import time
from typing import IO, Any

from easywork.capture.opencv import CameraSource
from easywork.core.clock import SystemClock
from easywork.core.types import Frame, HandObservation
from easywork.runtime import EngineRuntime


class FailingTracker:
    """Fail after capture starts, to exercise cleanup of a real camera."""

    def process(self, frame: Frame) -> HandObservation | None:
        raise RuntimeError("simulated tracker failure")

    def close(self) -> None:
        pass


def check_error_cleanup() -> None:
    clock = SystemClock()
    runtime = EngineRuntime(lambda: CameraSource(clock), FailingTracker, clock, lambda _: None)
    try:
        runtime.start()
        deadline = time.monotonic() + 20
        while runtime.diagnostics()["running"] and time.monotonic() < deadline:
            time.sleep(0.1)
        result = runtime.diagnostics()
        if result["running"] or result["error"] != "simulated tracker failure":
            raise RuntimeError(f"unexpected error-path result: {result}")
    finally:
        runtime.stop()


def read_responses(stream: IO[str], output: queue.Queue[dict[str, Any]]) -> None:
    for line in stream:
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(message, dict) and message.get("type") == "res":
            output.put(message)


def check_process_shutdown(*, use_stop: bool) -> None:
    process = subprocess.Popen(
        [sys.executable, "-m", "easywork.app", "--stdio"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1,
    )
    assert process.stdin is not None and process.stdout is not None
    responses: queue.Queue[dict[str, Any]] = queue.Queue()
    reader = threading.Thread(target=read_responses, args=(process.stdout, responses), daemon=True)
    reader.start()
    try:
        process.stdin.write(json.dumps({
            "v": 1, "type": "req", "id": "start", "method": "gesture_mode.start",
        }) + "\n")
        process.stdin.flush()
        reply = responses.get(timeout=90)
        if reply.get("id") != "start" or not reply.get("ok"):
            raise RuntimeError(f"camera start failed: {reply}")
        time.sleep(1)
        if use_stop:
            process.stdin.write(json.dumps({
                "v": 1, "type": "req", "id": "stop", "method": "gesture_mode.stop",
            }) + "\n")
            process.stdin.flush()
            reply = responses.get(timeout=30)
            if reply.get("id") != "stop" or not reply.get("ok"):
                raise RuntimeError(f"camera stop failed: {reply}")
            process.stdin.write(json.dumps({
                "v": 1, "type": "req", "id": "diagnostics", "method": "diagnostics.get",
            }) + "\n")
            process.stdin.flush()
            reply = responses.get(timeout=30)
            state = reply.get("result", {})
            if not reply.get("ok") or state.get("running") or state.get("error"):
                raise RuntimeError(f"camera cleanup reported an error: {reply}")
        process.stdin.close()
        if process.wait(timeout=30) != 0:
            raise RuntimeError("engine exited with an error")
    finally:
        if process.poll() is None:
            process.kill()
            process.wait(timeout=10)
        reader.join(timeout=5)
        process.stdout.close()


def main() -> None:
    argparse.ArgumentParser(description=__doc__).parse_args()
    print("Checking cleanup after a simulated tracker error...", flush=True)
    check_error_cleanup()
    print("Checking explicit stop using the real engine process...", flush=True)
    check_process_shutdown(use_stop=True)
    print("Checking stdin close using the real engine process...", flush=True)
    check_process_shutdown(use_stop=False)
    print("All three lifecycle checks passed. Confirm the camera light is off.", flush=True)


if __name__ == "__main__":
    main()

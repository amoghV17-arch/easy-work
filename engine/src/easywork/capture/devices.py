"""List Windows Plug and Play camera candidates without opening devices."""

import json
import subprocess
from collections.abc import Callable
from typing import TypedDict


class CameraDevice(TypedDict):
    name: str
    instance_id: str
    device_class: str


_QUERY = (
    "[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new(); "
    "Get-PnpDevice -PresentOnly -ErrorAction Stop | "
    "Where-Object { $_.Class -in @('Camera','Image') } | "
    "Select-Object Class,FriendlyName,InstanceId | ConvertTo-Json -Compress"
)


def _run_query() -> str:
    try:
        result = subprocess.run(
            ["powershell.exe", "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", _QUERY],
            check=True, capture_output=True, timeout=15,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        return result.stdout.decode("utf-8-sig")
    except (OSError, subprocess.SubprocessError, UnicodeError) as error:
        raise RuntimeError("could not enumerate camera candidates") from error


def list_devices(query: Callable[[], str] = _run_query) -> list[CameraDevice]:
    raw = query().strip()
    if not raw:
        return []
    parsed = json.loads(raw)
    entries = parsed if isinstance(parsed, list) else [parsed]
    return [
        {"name": str(item.get("FriendlyName") or "Unknown device"),
         "instance_id": str(item["InstanceId"]), "device_class": str(item["Class"])}
        for item in entries
    ]

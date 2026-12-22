"""Verify a local model before handing it to the tracking library."""

import hashlib
import json
from pathlib import Path


def verify_model(model_path: Path, lock_path: Path) -> None:
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    expected = lock["models"][model_path.name]["sha256"]
    digest = hashlib.sha256()
    with model_path.open("rb") as model:
        for chunk in iter(lambda: model.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ValueError(f"model hash mismatch: {model_path.name}")

#!/usr/bin/env python3
"""Download model files and pin or verify their SHA-256. Standard library only.

First download of a model has no pinned hash, so the hash is recorded
(trust on first use) and a notice asks you to check the model card.
After that every run verifies against models/models.lock.json.

Offline or behind a proxy: download the file yourself and use
  python tools/fetch_models.py --from-file path/to/hand_landmarker.task --name hand_landmarker.task
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT / "models"
LOCK = MODELS / "models.lock.json"

# URL as given in the MediaPipe Hand Landmarker documentation. Verify it in M0.
DEFAULT_MODELS = {
    "hand_landmarker.task": "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task",
}


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_lock() -> dict:
    if LOCK.exists():
        return json.loads(LOCK.read_text(encoding="utf-8"))
    return {"models": {}}


def save_lock(lock: dict) -> None:
    MODELS.mkdir(parents=True, exist_ok=True)
    LOCK.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def verify_or_pin(name: str, path: Path, url: str | None) -> int:
    lock = load_lock()
    entry = lock["models"].setdefault(name, {"url": url or "", "sha256": ""})
    if url and not entry.get("url"):
        entry["url"] = url
    digest = sha256_of(path)
    pinned = entry.get("sha256", "")
    if not pinned:
        entry["sha256"] = digest
        save_lock(lock)
        print(f"pinned {name}: {digest}")
        print("This hash was recorded on first download. Check the model card and license before you rely on it.")
        return 0
    if pinned != digest:
        print(f"HASH MISMATCH for {name}\n  pinned: {pinned}\n  actual: {digest}", file=sys.stderr)
        return 2
    print(f"verified {name}: {digest}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from-file", type=Path, help="use a file you downloaded yourself")
    ap.add_argument("--name", help="model file name when using --from-file")
    args = ap.parse_args()
    MODELS.mkdir(parents=True, exist_ok=True)

    if args.from_file:
        if not args.name:
            ap.error("--from-file needs --name")
        dest = MODELS / args.name
        shutil.copyfile(args.from_file, dest)
        return verify_or_pin(args.name, dest, DEFAULT_MODELS.get(args.name))

    rc = 0
    for name, url in DEFAULT_MODELS.items():
        dest = MODELS / name
        if not dest.exists():
            print(f"downloading {name}")
            try:
                urllib.request.urlretrieve(url, dest)
            except OSError as e:
                print(f"download failed: {e}\nDownload it manually and rerun with --from-file.", file=sys.stderr)
                return 1
        rc = max(rc, verify_or_pin(name, dest, url))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())

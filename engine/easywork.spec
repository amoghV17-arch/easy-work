# PyInstaller build for the Windows engine. Run tools/fetch_models.py first.
import hashlib
import json
from pathlib import Path

from PyInstaller.utils.hooks import collect_all

root = Path(SPECPATH).parent
model = root / "models" / "hand_landmarker.task"
lock = root / "models" / "models.lock.json"
if not model.is_file():
    raise SystemExit("Missing hand model. Run python tools/fetch_models.py first.")
expected = json.loads(lock.read_text(encoding="utf-8"))["models"][model.name]["sha256"]
if hashlib.sha256(model.read_bytes()).hexdigest() != expected:
    raise SystemExit("Hand model hash mismatch. Run python tools/fetch_models.py again.")

mp_datas, mp_binaries, mp_hidden = collect_all("mediapipe")
cv_datas, cv_binaries, cv_hidden = collect_all("cv2")
a = Analysis(
    [str(root / "engine" / "entry.py")],
    pathex=[str(root / "engine" / "src")],
    binaries=mp_binaries + cv_binaries,
    datas=mp_datas + cv_datas + [(str(model), "models"), (str(lock), "models")],
    hiddenimports=mp_hidden + cv_hidden,
    hookspath=[], hooksconfig={}, runtime_hooks=[], excludes=[], noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [], exclude_binaries=True, name="easywork-engine",
    debug=False, bootloader_ignore_signals=False, strip=False, upx=False,
    console=True, manifest=str(root / "engine" / "easywork.manifest"),
)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name="easywork-engine")

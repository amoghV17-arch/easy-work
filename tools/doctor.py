#!/usr/bin/env python3
"""Check that the tools EASY-WORK needs are installed. Standard library only.

Install hints use winget ids as I know them. If winget cannot find one,
run `winget search <name>` and use the id it shows.
"""
from __future__ import annotations

import platform
import shutil
import subprocess
import sys

# name, command to run for the version, install hint, required
TOOLS = [
    ("git", ["git", "--version"], "winget install --id Git.Git -e", True),
    ("python 3.12", ["py", "-3.12", "--version"] if platform.system() == "Windows" else ["python3.12", "--version"],
     "winget install --id Python.Python.3.12 -e", True),
    ("uv", ["uv", "--version"], "winget install --id astral-sh.uv -e", True),
    ("node", ["node", "--version"], "winget install --id OpenJS.NodeJS.LTS -e", True),
    ("pnpm", ["pnpm", "--version"], "npm install -g pnpm   (or: corepack enable)", True),
    ("rustc", ["rustc", "--version"], "winget install --id Rustlang.Rustup -e", True),
    ("cargo", ["cargo", "--version"], "installed together with rustup", True),
    ("just", ["just", "--version"], "winget install --id Casey.Just -e", True),
    ("pyinstaller (via uv, needed at M1)", ["uv", "run", "--with", "pyinstaller", "pyinstaller", "--version"],
     "installed on demand by uv", False),
]

NOTES_WINDOWS = [
    "Tauri on Windows also needs the Microsoft C++ Build Tools and the WebView2 runtime.",
    "See the Tauri prerequisites page for your Windows version.",
]


def run(cmd: list[str]) -> str | None:
    exe = shutil.which(cmd[0])
    if exe is None:
        return None
    try:
        out = subprocess.run([exe, *cmd[1:]], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    text = (out.stdout or out.stderr).strip().splitlines()
    return text[0] if out.returncode == 0 and text else None


def main() -> int:
    print(f"EASY-WORK doctor on {platform.system()} {platform.release()}, python {sys.version.split()[0]}")
    missing_required = 0
    for name, cmd, hint, required in TOOLS:
        ver = run(cmd)
        if ver:
            print(f"  ok       {name:34} {ver}")
        else:
            tag = "MISSING" if required else "skipped"
            print(f"  {tag:8} {name:34} {hint}")
            if required:
                missing_required += 1
    if platform.system() == "Windows":
        for n in NOTES_WINDOWS:
            print(f"  note     {n}")
    print(f"{missing_required} required tools missing")
    return 1 if missing_required else 0


if __name__ == "__main__":
    raise SystemExit(main())

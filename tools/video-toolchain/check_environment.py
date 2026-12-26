#!/usr/bin/env python3
"""Read-only environment check for SONIX video-production tools."""
from __future__ import annotations
import re
import shutil
import subprocess
import sys

def version_tuple(value: str):
    return tuple(int(x) for x in re.findall(r"\d+", value)[:3])

def run_version(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=12)
        output = (result.stdout or result.stderr).strip().splitlines()
        return output[0] if output else f"exit code {result.returncode}"
    except Exception as exc:
        return f"unavailable ({exc})"

failures = []
print("SONIX video toolchain environment check")
print("=" * 42)
print(f"Python: {'.'.join(map(str, sys.version_info[:3]))} ({sys.executable})")
if sys.version_info < (3, 10):
    failures.append("Python 3.10 or newer is required.")

for name, minimum, command in [
    ("node", (18, 0), ["node", "--version"]),
    ("npm", (8, 0), ["npm", "--version"]),
]:
    path = shutil.which(name)
    if not path:
        print(f"{name:10} MISSING")
        failures.append(f"{name} is required.")
        continue
    raw = run_version(command)
    parsed = version_tuple(raw)
    print(f"{name:10} {raw} ({path})")
    if parsed and parsed[:2] < minimum:
        failures.append(f"{name} {minimum[0]}.{minimum[1]} or newer is required.")

for name in ("ffmpeg", "ffprobe", "git"):
    path = shutil.which(name)
    if not path:
        print(f"{name:10} MISSING")
        failures.append(f"{name} is required on PATH.")
    else:
        command = [name, "-version"] if name != "git" else [name, "--version"]
        print(f"{name:10} {run_version(command)} ({path})")

print("=" * 42)
if failures:
    print("NOT READY:")
    for item in failures:
        print(f"- {item}")
    sys.exit(1)
print("READY: baseline tools are present. Run tool-specific setup and smoke tests next.")

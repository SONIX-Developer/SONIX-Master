#!/usr/bin/env python3
"""Repository-level SONIX stack checks; runtime tests are executed by GitHub Actions."""
from pathlib import Path
import configparser
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
checks = []

def check(label, ok, detail=""):
    checks.append((label, bool(ok), detail))
    if not ok:
        errors.append(label)

def read(rel):
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""

# Parse the authoritative submodule manifest and verify real checkouts.
cfg = configparser.ConfigParser()
cfg.read(ROOT / ".gitmodules", encoding="utf-8")
modules = [(section, cfg[section].get("path", "")) for section in cfg.sections()]
check("exactly nine declared submodules", len(modules) == 9, f"found {len(modules)}")
status = subprocess.run(["git", "submodule", "status", "--recursive"], cwd=ROOT,
                        text=True, capture_output=True)
lines = [line for line in status.stdout.splitlines() if line.strip()]
check("submodule status command", status.returncode == 0, status.stderr.strip())
for section, rel in modules:
    p = ROOT / rel
    result = subprocess.run(["git", "-C", str(p), "rev-parse", "HEAD"],
                            text=True, capture_output=True) if p.exists() else None
    ok = bool(result and result.returncode == 0 and result.stdout.strip())
    check(f"initialized submodule: {rel}", ok, result.stderr.strip() if result else "path missing")
    line = next((x for x in lines if x[1:].split()[1:2] == [rel]), "")
    check(f"pinned submodule commit: {rel}", bool(line) and line[0] == " ",
          line[:100] or "missing from git submodule status")

# Required repository assets and governing instructions.
required = [
    "assets/fonts/Kalam-Regular.ttf",
    "assets/fonts/Kalam-OFL.txt",
    "assets/fonts/Inter-Variable.ttf",
    "SCD_Reel_Production_Studio_Universal_v3.6.2/skills/scd-reel-production-studio/SKILL.md",
    "SCD_Reel_Production_Studio_Universal_v3.6.2/skills/scd-reel-production-studio/workflows/sonix-audio-production.md",
    "SCD_Reel_Production_Studio_Universal_v3.6.2/skills/scd-reel-production-studio/workflows/sonix-motion-and-typography.md",
    "SONIX_SKILL_CONFLICT_RESOLUTION.md",
    "sonix-instagram-scriptwriting/SKILL.md",
]
for rel in required:
    check(f"required file: {rel}", (ROOT / rel).is_file(), "present" if (ROOT / rel).is_file() else "missing")

font = ROOT / "assets/fonts/Kalam-Regular.ttf"
if font.exists():
    data = font.read_bytes()
    check("Kalam TTF signature", data[:4] in (b"\x00\x01\x00\x00", b"OTTO"), data[:4].hex())
    check("Kalam font is non-empty", len(data) > 100_000, f"{len(data)} bytes")
lic = read("assets/fonts/Kalam-OFL.txt")
check("Kalam OFL licence text", "SIL OPEN FONT LICENSE Version 1.1" in lic and "Indian Type Foundry" in lic)

scd = read("SCD_Reel_Production_Studio_Universal_v3.6.2/skills/scd-reel-production-studio/SKILL.md")
audio = read("SCD_Reel_Production_Studio_Universal_v3.6.2/skills/scd-reel-production-studio/workflows/sonix-audio-production.md")
conflicts = read("SONIX_SKILL_CONFLICT_RESOLUTION.md")
script = read("sonix-instagram-scriptwriting/SKILL.md")
check("SCD permits narration and audio", "Full audio production is supported" in scd and "Do not generate narration" not in scd)
check("Bunty identity configured", "Bunty - Punchy, Crisp and Reel King" in audio and "FZkK3TvQ0pjyDmT8fzIW" in audio)
check("conflict policy permits all audio", "No skill, submodule, or agent default may impose a blanket prohibition" in conflicts)
check("Wikipedia AI-writing guidance included", "Signs of AI writing" in script and "Do not label a script" in script)
check("Opus Motion mandatory in SCD", "Opus Motion is mandatory" in scd)
check("SCD conflict resolver linked", "SONIX_SKILL_CONFLICT_RESOLUTION.md" in scd)

# Ensure the key upstream skill files are present after recursive checkout.
upstream = {
    "vendor/cinetic/skills/cinetic-studio/SKILL.md",
    "vendor/opus-motion-library/AGENTS.md",
    "vendor/opus-motion-library/README.md",
    "vendor/motionmaxxing/SKILL.md",
    "third_party/clipwing-skills/skills/real-sfx/SKILL.md",
    "third_party/earshot/README.md",
    "third_party/video-shotcraft/SKILL.md",
    "third_party/remotion-skills/README.md",
    "third_party/openmontage/README.md",
    "third_party/watch-video/skills/watch-video/SKILL.md",
}
for rel in upstream:
    check(f"upstream instructions present: {rel}", (ROOT / rel).is_file(), "present" if (ROOT / rel).is_file() else "not found in checkout")

for label, ok, detail in checks:
    print(f"{'PASS' if ok else 'FAIL'} | {label}" + (f" | {detail}" if detail else ""))
print(f"\n{sum(ok for _, ok, _ in checks)}/{len(checks)} checks passed")
sys.exit(1 if errors else 0)

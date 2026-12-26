# SONIX video and sound skills

Pinned upstream sources are exposed through symbolic links; original source files and licenses remain unchanged.

## Video skills and systems
- [VideoShotCraft](video-shotcraft/SKILL.md) — editable product promos using real product pages, shot recipes, Remotion, beat sync and sound design.
- [Official Remotion Agent Skills](remotion-skills/README.md) — all official skills: best practices, creation, markup, Studio, rendering, captions, docs, elements, maps, multimedia, interactivity, SaaS, licensing and upgrades.
- [watch-video](watch-video/SKILL.md) — timestamped, evidence-based video analysis; it does not edit or render.
- [OpenMontage](../tools/openmontage/README.md) — a complete, separate video-production system, not a single skill.
- Existing sound skills: Real SFX, Earshot and Real Sound.

## Runtime baseline
- Python 3.10+ with venv and pip.
- Node.js 18+ with npm and npx.
- FFmpeg and ffprobe on PATH.
- Git with submodule support.
- A coding agent able to run local commands and inspect generated images.

Initialize sources using git submodule update --init --recursive. Run python tools/video-toolchain/check_environment.py. See [Video Toolchain Setup](../tools/video-toolchain/README.md).

Adding sources does not install system binaries or packages on a computer. FFmpeg is a system dependency, not a skill. VideoShotCraft is product-promo focused and does not replace SONIX Instagram scriptwriting. watch-video analyzes but does not edit. OpenMontage remains isolated with its own operating guide and license.

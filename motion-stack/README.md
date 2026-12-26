# SONIX Motion Stack

This directory documents the motion-graphics toolchain vendored as Git submodules.

## Components

| Component | Pinned upstream | Role in SONIX |
|---|---|---|
| Cinetic | `Leonxlnx/cinetic` | Primary motion direction and Remotion production toolkit. Skill: `vendor/cinetic/skills/cinetic/SKILL.md` |
| Opus Motion Library | `GovinduSasanka/opus-motion-library` | Reusable motion reference/library. Agent skill: `vendor/opus-motion-library/.claude/skills/opus-motion/SKILL.md` |
| Motionmaxxing | `Tejashmakwana/motionmaxxing` | Secondary art-direction, critique and quality-control skill. Skill: `vendor/motionmaxxing/SKILL.md` |

## Intended precedence

1. Use Cinetic as the primary production workflow for SONIX motion-graphics and Remotion work.
2. Consult Opus Motion Library for reusable motion patterns/components; do not duplicate its library into Cinetic.
3. Use Motionmaxxing as a secondary critique and art-direction reference, not as a competing production pipeline.
4. Preserve SONIX's approved brand identity, overlays, reference-reel direction, narration/SFX approval gates and existing production constraints. Third-party defaults do not override SONIX requirements.

## Clone and update

Clone this repository with its dependencies:

```bash
git clone --recurse-submodules https://github.com/SONIX-Developer/SONIX-Master.git
```

If already cloned:

```bash
git submodule update --init --recursive
```

To update an upstream dependency intentionally, review its changes and license notices first, then update that submodule pointer in a separate commit.

## Licensing and attribution

These are linked upstream repositories, not flattened copies. Their source files, licenses and third-party notices remain with each submodule. Review the license and notices inside each dependency before redistributing any derived package or media.

- Cinetic: MIT (upstream `LICENSE`)
- Opus Motion Library: inspect upstream `LICENSE` and `THIRD_PARTY_NOTICES.md`
- Motionmaxxing: Apache-2.0 (upstream `LICENSE` and `NOTICE`)

## Pinned revisions

The submodule pointers in the parent Git tree pin exact upstream commits. They are intentionally not floating branch references.

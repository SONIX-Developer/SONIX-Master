# SONIX Motion Stack

This directory documents the motion-graphics toolchain linked as Git submodules.

## Components

| Component | Pinned upstream | Role in SONIX |
|---|---|---|
| Cinetic | `Leonxlnx/cinetic` | Complementary creative direction, motion-design craft, music-led edit principles and review. |
| Opus Motion Library | `GovinduSasanka/opus-motion-library` | Mandatory reusable motion catalogue and source integration for code-produced SONIX Reels. |
| Motionmaxxing | `Tejashmakwana/motionmaxxing` | Complementary GSAP timing, art direction and render critique. |

## Intended precedence

1. SCD Reel Production Studio is the production orchestrator and owns the workflow, approvals, scene-level design and QA.
2. Opus Motion is mandatory for code-produced SONIX Reels. Read its agent instructions and integration guidance before selecting, previewing, importing and rendering motion components.
3. Cinetic supplies complementary creative direction, motion-design craft and review; it does not replace Opus Motion integration.
4. Motionmaxxing supplies complementary timing, art direction and critique; it does not replace Opus Motion or create a competing production pipeline.
5. Preserve SONIX's approved brand identity, overlays, reference-Reel direction, narration/SFX approval gates and existing production constraints. Third-party defaults do not override SONIX requirements.

## Clone and update

Clone this repository with its dependencies:

```bash
git clone --recurse-submodules https://github.com/SONIX-Developer/SONIX-Master.git
```

If already cloned:

```bash
git submodule update --init --recursive
```

To update an upstream dependency intentionally, review its changes and licence notices first, then update that submodule pointer in a separate commit.

## Licensing and attribution

These are linked upstream repositories, not flattened copies. Their source files, licences and third-party notices remain with each submodule. Review the licence and notices inside each dependency before redistributing any derived package or media.

- Cinetic: MIT (upstream `LICENSE`)
- Opus Motion Library: inspect upstream `LICENSE` and `THIRD_PARTY_NOTICES.md`
- Motionmaxxing: Apache-2.0 (upstream `LICENSE` and `NOTICE`)

## Pinned revisions

The submodule pointers in the parent Git tree pin exact upstream commits. They are intentionally not floating branch references.

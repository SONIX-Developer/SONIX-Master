# SCD Reel Production Studio — Universal Plugin

**Version:** 3.6.2 — Minimal Focus + Persistent Creator Overlay (Visual-Only)  
**Primary skill:** `scd-reel-production-studio`

A portable, approval-led visual reel-production skill for minimal focused short-form storytelling, a persistent SONIX chapter/avatar/progress header, restrained motion graphics, avatar animation, reference-led QA, and verified delivery.

## What's new in v3.6.2
- Added a universal persistent reel header: completed-chapter counter at top-right; small official SONIX avatar plus `SONIX_Developer` at top-left; thin grey progress track below, filling crimson across the global reel timeline.
- Added one medium-sized key word/short phrase from the current beat below the progress line. This is a separate overlay and does not replace the approved SONIX subtitle-reference treatment.
- Added host-neutral implementation guidance and explicit QA checks for persistence, safe areas, chapter boundaries, and progress accuracy.
- Preserved all unrelated v3.6.0 skill content, workflows, assets, references, and integration requirements.

## What's new in v3.6.0
- Minimal, focused composition: fewer prominent elements, one clear focal point per scene, stronger negative space, and restrained supporting motion.
- Concise intentional display copy and essential UI labels; the master SONIX registry governs subtitles. Follow the designated subtitle reference and do not impose a blanket no-subtitles rule.
- Preserved the existing v3.5 production pipeline, references, avatar assets, Opus Motion integration, credit controls, approval gates, and brand system unless directly superseded by these two changes.

## What's new in v3.5
- Added a SONIX two-level typography system: oversized bold crimson/burgundy/maroon key phrases in the main display area, with complete sentence subtitles consistently at the bottom.
- Locked moderately fast, readable pacing: energetic but not rushed or sluggish.
- Added richer explainer animation guidance for diagrams, UI interactions, counters, process flows, transformations, layered typography, and varied transitions.
- Added KEEP / REFINE / REBUILD preservation rules so strong existing scenes and assets are not needlessly replaced.

## What's retained from v3.4
- Mandatory actual Opus Motion integration, with inspect → search → preview → integrate → import → render → verify.
- Hard stop when the host cannot access the library; no silent imitation or false completion claims.
- Visual-only package: no narration, TTS, speech, or voice-generation tools/workflows.

## Package structure
- `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`: plugin metadata.
- `skills/scd-reel-production-studio/SKILL.md`: main visual-only skill.
- `skills/scd-reel-production-studio/workflows/`: avatar motion, lip-sync (user-supplied audio only), production, QA, delivery, credit control, and SONIX motion/typography procedures.
- `skills/scd-reel-production-studio/references/`: motion-graphics library and avatar/art-direction guidance.
- `skills/scd-reel-production-studio/assets/sonix-anime-avatar.png`: bundled SONIX avatar.
- `Reference_Reels/`: original package reference media, where present.

## Install
Use the host's native plugin/skill importer. Keep the complete `skills/scd-reel-production-studio/` folder intact so the bundled avatar remains available. Compatibility is host-dependent; a manifest does not guarantee video rendering, file access, or external MCP support.

## Safe test prompt
“Use SCD Reel Production Studio v3.6.2 in visual-only mode. Inspect my reference reels and avatar, then propose a visual concept, on-screen copy, storyboard, palette, and motion-library plan. Use the actual Opus Motion Library: inspect its catalogue, preview candidates, integrate real source modules into Remotion, import them into the composition, and verify them in a rendered proof. Do not substitute lookalikes. Keep the persistent chapter/avatar/progress header and medium-sized key-phrase overlay. Follow the master SONIX subtitle reference where subtitles are used. Do not generate narration, TTS, dialogue, or voice audio. Do not render the full reel until I approve.”

## Important
This package is an instruction/skill/reference bundle. It does not include a renderer, paid credits, API keys, external accounts, or a guarantee of universal platform support. It does not include any narration or speech-generation tool. Lip-sync guidance is limited to an authorized audio clip supplied by the user. It never publishes without explicit approval.

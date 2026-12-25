# SCD Reel Production Studio — Universal Plugin

**Version:** 3.6.1 — Minimal Focus + Persistent Creator Overlay (Visual-Only)  
**Primary skill:** `scd-reel-production-studio`

A portable, approval-led visual reel-production skill for minimal focused short-form storytelling, a persistent SONIX chapter/avatar/progress header, restrained motion graphics, avatar animation, reference-led QA, and verified delivery.

## What's new in v3.6.2
- Added a universal persistent reel header: completed-chapter counter at top-right; small official SONIX avatar plus `SONIX_Developer` at top-left; thin grey progress track below, filling crimson across the global reel timeline.
- Added one medium-sized key word/short phrase from the current beat below the progress line; never show full spoken sentences or subtitles.
- Added host-neutral implementation guidance and explicit QA checks for persistence, safe areas, chapter boundaries, and progress accuracy.
- Preserved all unrelated v3.6.0 skill content, workflows, assets, references, and integration requirements.

## What's new in v3.6.0
- Minimal, focused composition: fewer prominent elements, one clear focal point per scene, stronger negative space, and restrained supporting motion.
- Strict no-subtitles policy: no transcript captions, dialogue captions, karaoke text, automatic caption overlays, subtitle tracks, or SRT/VTT files. Concise intentional headlines and essential UI labels remain allowed.
- Preserved the existing v3.5 production pipeline, references, avatar assets, Opus Motion integration, credit controls, approval gates, and brand system unless directly superseded by these two changes.

## What's new in v3.5
- Added a SONIX two-level typography system: oversized bold crimson/burgundy/maroon key phrases in the main display area, with complete sentence subtitles consistently at the bottom.
- Locked moderately fast, readable pacing: energetic but not rushed or sluggish.
- Added richer explainer animation guidance for diagrams, UI interactions, counters, process flows, transformations, layered typography, and varied transitions.
- Added KEEP / REFINE / REBUILD preservation rules so strong existing scenes and assets are not needlessly replaced.
- Set Documentary (curious, cinematic, modern electronic/ambient) as the preferred recurring music direction for future SONIX reels when music is requested; explicit no-music briefs remain silent.

## What's retained from v3.4
- Mandatory actual Opus Motion integration, with inspect → search → preview → integrate → import → render → verify.
- Hard stop when the host cannot access the library; no silent imitation or false completion claims.
- Visual-only package: no narration, TTS, speech, or voice-generation tools/workflows.

## What's new in v3.4
- Made the actual Opus Motion Library a mandatory dependency for code-produced reels.
- Added a strict inspect → search → preview → integrate real source → import → render → verify workflow.
- Added a hard stop when the host cannot access the library; no silent CSS/other-library imitation or false completion claims.
- Kept the package visual-only: no narration, TTS, speech, or voice-generation tools/workflows.

## What's retained from v3.3
- Removed all narration/TTS/voice-generation workflows and tools. This is a visual-only package.
- Added dedicated avatar head-animation and user-supplied-audio-only lip-sync guides.
- Added a curated free motion-graphics library guide, led by the MIT-licensed Opus Motion Library, plus Remotion components and core animation engines.
- Updated SONIX's palette: ivory/beige, crimson, burgundy/maroon, carbon black, white, and grey.
- Preserved the five supplied reference reels and approved anime avatar.

## Package structure
- `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`: plugin metadata.
- `skills/scd-reel-production-studio/SKILL.md`: main visual-only skill.
- `skills/scd-reel-production-studio/workflows/`: avatar motion, lip-sync (user-supplied audio only), production, QA, delivery, credit control, and SONIX motion/typography procedures.
- `skills/scd-reel-production-studio/references/motion-graphics-library.md`: curated free animation/motion-graphics integrations and licensing cautions.
- `skills/scd-reel-production-studio/workflows/opus-motion-integration.md`: mandatory Opus Motion integration and verification gate.
- `skills/scd-reel-production-studio/assets/sonix-anime-avatar.png`: bundled SONIX avatar.
- `Reference_Reels/`: five supplied visual references.

## Install
Use the host's native plugin/skill importer. Keep the complete `skills/scd-reel-production-studio/` folder intact so the bundled avatar remains available. If the host accepts plugin ZIPs, import the archive and select its top-level folder if prompted. Compatibility is host-dependent; a manifest does not guarantee video rendering, file access, or external MCP support.

## Safe test prompt
“Use SCD Reel Production Studio v3.6.2 in visual-only mode. Inspect my reference reels and avatar, then propose a visual concept, on-screen copy, storyboard, palette, and motion-library plan. Use the actual Opus Motion Library: inspect its catalogue, preview candidates, integrate real source modules into Remotion, import them into the composition, and verify them in a rendered proof. Do not substitute lookalikes. Keep the persistent chapter/avatar/progress header and medium-sized key-phrase-only overlay. Do not add subtitles. Do not generate narration, TTS, dialogue, or voice audio. Do not render the full reel until I approve.”

## Important
This package is an instruction/skill/reference bundle. It does not include a renderer, paid credits, API keys, external accounts, or a guarantee of universal platform support. It does not include any narration or speech-generation tool. Lip-sync guidance is limited to an authorized audio clip supplied by the user. It never publishes without explicit approval.

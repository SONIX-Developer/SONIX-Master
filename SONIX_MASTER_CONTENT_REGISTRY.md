# SONIX Master Content Registry and Production Standard

## Identity and visual system
- Brand: SONIX
- Exact account label: `SONIX_Developer`
- Positioning: Creative Developer
- Palette: noir, crimson and warm cream
- Direction: premium, minimal, cinematic, editorial
- Format: vertical 9:16; target 1080 × 1920
- Primary typeface: Inter (included under `assets/fonts/`)
- Special handwritten typeface for the creator-name/account-name treatment in the final CTA: **Kalam Regular**; canonical asset `assets/fonts/Kalam-Regular.ttf` with `assets/fonts/Kalam-OFL.txt`. Kalam is distributed as static Light/Regular/Bold weights, not a variable font. Use the local Regular font; do not substitute another typeface.
- No full SONIX logo or symbol-only logo is required. Do not create or add either.

## Canonical folders
1. `references/` — supplied reference Reels, existing footage, subtitle/cover references and reference documentation.
2. `assets/` — official avatar and reusable brand assets, including approved fonts.

Keep source files unchanged. Keep existing project and skill folders; nested skill-support directories are not alternate media libraries.

## Persistent Reel overlays
- Top-left: official avatar + exact label `SONIX_Developer`.
- Top-right: chapter counter.
- Progress line: thin neutral-grey track with crimson progress fill.
- Subtitles: follow `references/Existing_Footage/SONIX_App_Teaser_final.mp4` for typography, positioning, emphasis/highlighting, animation and presentation. Subtitles are permitted; never impose a blanket ban.
- A separate concise key-phrase overlay may be used below the progress line; it is not a replacement for the subtitle layer.
- Keep overlays aligned, mobile-safe and consistent throughout the Reel.

## Reference inventory and hierarchy
- **Priority visual reference: NaraRouter Reel** — `NaraRouter_Priority_Visual_Reference.mp4`. Give this Reel particular weight when deriving SONIX's visual direction, while still studying it alongside the other overall references.
- Overall visual reference: `MadeToScale_Visual_Reference.mp4`.
- Overall visual reference: `SONIX_Visual_Reference_03.mp4`.
- Existing WebSoln motion/SFX reference: `Reference_Reel_05_WebSoln_SFX.mp4`. This has the additional role of informing SFX, visual pops, motion accents, impact effects and transitions.
- Study all overall references together for editing, pacing, storytelling, transitions, composition, visual language and presentation. NaraRouter is the priority reference, not the only reference.
- `SONIX-Cover-Page-Reference.webp` governs cover composition, typography, character placement, lighting and headline hierarchy.
- `Existing_Footage/SONIX_App_Teaser_final.mp4` is the designated subtitle-style reference.
- Four scriptwriting Reels and the Dopamine Loop PDF were intentionally consolidated into the dedicated scriptwriting skill and are intentionally excluded as standalone repository files. Do not report them as missing.
- Preserve reference originals; do not reproduce another creator's work frame-for-frame.

## Unified scriptwriting framework
Use `sonix-instagram-scriptwriting/SKILL.md` as the single canonical scriptwriting authority. `sonix-unified-scriptwriting/SKILL.md` is retained only as a compatibility pointer and must not be treated as a second framework. Core sequence: problem-first hook → stakes/context → central curiosity question → story development/escalation → solution reveal → payoff → CTA or natural re-hook. Supporting craft includes curiosity, open loops, fair unexpected turns, re-hooks, pacing and natural conversational Hinglish when requested. Keep claims factual. Never rewrite or shorten an approved script without permission.

## Social production
- Social Intelligence: trend/topic research, competitor patterns, audience insights, Reel analysis, hook research and content packaging.
- Creator Production: ideation, creator storytelling, hooks, scripts, human-writing checks, storyboards, art direction, voice direction and sound direction.
- Exclude scheduling, auto-posting, DM/comment automation, lead generation, account management and unrelated social-management workflows.
- Avoid duplicate motion-production capabilities; use the established motion stack.

## Motion graphics stack
Keep upstream Git submodules and attribution: `vendor/cinetic/`, `vendor/opus-motion-library/`, and `vendor/motionmaxxing/`. Do not flatten or vendor duplicate copies. Review upstream licenses and notices before dependency updates or redistribution.

## Additional sound and video toolchain
- Sound/audio skills: `skills/earshot`, `skills/real-sfx`, `skills/real-sound`.
- Video production and review skills: `skills/remotion-skills`, `skills/video-shotcraft`, `skills/watch-video`.
- OpenMontage integration: `tools/openmontage`.
- Their upstream sources are linked through the corresponding `third_party/` submodules; preserve attribution and check upstream licences before updates.

## Audio and video production layers
Keep voice narration, background music, sound effects, motion graphics, visual transitions and final composition as separate editable layers. Use ElevenLabs only when narration is requested and only with approved SONIX voices; Bunty is a reference candidate, not an automatically approved production voice. Do not guess voice IDs or generate alternatives unnecessarily. Use the WebSoln reference for SFX. Do not generate audio or consume paid credits without request/approval. Remotion and FFmpeg are supported production tools. Keep editable source files and deliver a rendered MP4 when the host supports it.

## Production workflow and approvals
Research → ideas → topic approval → script → script approval → creative direction → storyboard → production → requested narration/BGM/SFX → rendering → QA → delivery → separate publishing approval. Never publish without explicit approval. Preserve approved scripts and existing footage. Classify existing footage as KEEP, REFINE or REBUILD; never rewrite or shorten approved material without permission.

## Quality assurance
Check hook strength, story continuity, natural Hinglish, factual accuracy, pacing/timing, subtitle-reference consistency, visual consistency, animation quality, SFX synchronization, voice clarity, brand identity, cover-page quality and final render integrity. Inspect the actual final render; distinguish PASS, FIXED, NOT VERIFIED and BLOCKED. Do not claim unperformed checks.

## Cross-platform portability
Keep skill instructions in portable Markdown. Target Claude, FreeBuff and ChatGPT without requiring unnecessary paid APIs or dependencies. Platform-specific installation support must be verified on each host; Markdown portability alone is not proof of native installation.

## Audit status (2026-12-27)
- Corrected reference inventory: three newly supplied visual references are identified, with NaraRouter explicitly designated as the priority visual reference.
- Original uploads are preserved as source media; do not replace them with transcodes or fabricated substitutes.
- Inter Variable font is included with its SIL Open Font License.
- Special handwritten font for the final CTA is pending user selection/supply.
- No full logo or symbol-only logo is required.
- Scriptwriting source Reels and PDF are intentionally excluded; their teaching is consolidated into the scriptwriting skill.
- Cloud toolchain configuration is present, but actual Codespaces creation, dependency installation, smoke tests and video rendering remain unverified until run.


## Approved narration and audio profile
- Narration: ElevenLabs library voice **Bunty - Punchy, Crisp and Reel King**.
- Voice ID: `FZkK3TvQ0pjyDmT8fzIW` (verified against the connected ElevenLabs Voice Library; Hindi, young male, standard accent, expressive/excited, social-media use case).
- Full workflow: `SCD_Reel_Production_Studio_Universal_v3.6.2/skills/scd-reel-production-studio/workflows/sonix-audio-production.md`.
- Keep voiceover, SFX and background music as separate editable layers. Use the WebSoln reel as the SFX reference. Music follows the Documentary direction when requested. Do not add audio automatically when the brief says otherwise.

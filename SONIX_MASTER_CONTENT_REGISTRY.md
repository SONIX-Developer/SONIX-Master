# SONIX Master Content Registry and Production Standard

## Identity and visual system
- Brand: SONIX
- Exact account label: `SONIX_Developer`
- Positioning: Creative Developer
- Palette: noir, crimson and warm cream (`#171412`, `#8F2438`, `#E8D9C3`)
- Direction: premium, minimal, cinematic, editorial
- Format: vertical 9:16; target 1080 × 1920
- Primary typeface: Inter (included under `assets/fonts/`)
- Special handwritten typeface for the creator-name/account-name treatment in the final CTA: **Kalam Regular**; canonical asset `assets/fonts/Kalam-Regular.ttf` with `assets/fonts/Kalam-OFL.txt`. Use the local Regular font; do not substitute another typeface.
- No full SONIX logo or symbol-only logo is required. Do not create, add or request either.

## Canonical folders
1. `references/` — supplied reference Reels, existing footage, subtitle/cover references and reference documentation.
2. `assets/` — official avatar and reusable brand assets, including approved fonts.

Keep source files unchanged. Keep existing project and skill folders; nested skill-support directories are not alternate media libraries.

## Reference media inventory

### Overall Reel references
All four files below collectively define SONIX's overall Reel style: editing, pacing, storytelling, transitions, composition, visual language and presentation.

- `references/Amanullah.mp4`
- `references/MadeToScale.mp4`
- `references/Mukku.Tech.mp4`
- `references/Reference_Reel_05_WebSoln_SFX.mp4`

The WebSoln Reel also has a dedicated SFX/motion-reference role: SFX choices and timing, visual pops, motion accents, animation styles, impact effects, visual emphasis and transitions. It remains an overall Reel reference as well.

### Subtitle and cover references
- `references/Existing_Footage/SONIX_App_Teaser_final.mp4` — subtitle typography, positioning, emphasis/highlighting, animation and presentation. Subtitles are allowed; no blanket no-subtitles rule applies.
- `references/SONIX-Cover-Page-Reference.webp` — official cover-page composition, layout, typography, hierarchy, character placement, background and lighting.

### Intentionally excluded scriptwriting sources
The four designated scriptwriting Reels and the Dopamine Loop PDF are intentionally excluded as repository media. Their source files are not required in `references/` and must not be reported as missing. The single canonical scriptwriting skill is `sonix-instagram-scriptwriting/SKILL.md`.

Preserve all existing media filenames and bytes. Do not rename the current files to obsolete proposed names or create substitute media.

## Official assets
- `assets/SONIX-Official-Avatar.png` — official anime avatar.
- `assets/SONIX-Official-Avatar.webp` — supplied WebP version of the official avatar.
- Preserve the original face, hairstyle, eyes, hoodie, crimson details, circular frame and S emblem. Do not redraw, regenerate, stylize, recolour, crop destructively or substitute the artwork.
- `assets/fonts/Inter-Variable.ttf` — primary typeface.
- `assets/fonts/Kalam-Regular.ttf` — handwritten creator-name/account-name treatment in the final CTA.
- Preserve the accompanying font licence files.
- A full logo and symbol-only logo are not required.

## Persistent Reel overlays
- Top-left: official avatar + exact label `SONIX_Developer`.
- Top-right: chapter counter.
- Progress line: thin neutral-grey track with crimson progress fill.
- Subtitles: follow `references/Existing_Footage/SONIX_App_Teaser_final.mp4`.
- A separate concise key-phrase overlay may be used below the progress line; it is not a replacement for the subtitle layer.
- Keep overlays aligned, mobile-safe and consistent throughout the Reel.

## Unified scriptwriting framework
Use `sonix-instagram-scriptwriting/SKILL.md` as the single canonical scriptwriting authority. `sonix-unified-scriptwriting/SKILL.md` is retained only as a compatibility pointer and must not be treated as a second framework.

Core sequence: problem-first hook → stakes/context → central curiosity question → story development/escalation → solution reveal → payoff → CTA or natural re-hook. Supporting craft includes curiosity, open loops, fair unexpected turns, re-hooks, pacing and natural conversational Hinglish when requested. Keep claims factual. Never rewrite or shorten an approved script without permission.

## Social production
- **SONIX Social Intelligence**: trend research, competitor research, audience insights, content strategy, topic research, Reel analysis, hook development, scriptwriting support and content packaging.
- **SONIX Creator Production**: content ideation, creator storytelling, hooks, scriptwriting, human-writing checks, storyboarding, art direction, voice direction and sound direction.
- Exclude scheduling, auto-posting, DM automation, comment automation, lead generation, account management and unrelated social-management workflows.
- Avoid duplicate motion-production capabilities; use the established motion stack.

## Motion graphics stack
Keep upstream Git submodules and original attribution:
- `vendor/cinetic/`
- `vendor/opus-motion-library/`
- `vendor/motionmaxxing/`

Opus Motion is mandatory for code-produced SONIX reels. Cinetic and Motionmaxxing provide complementary creative direction, timing and critique; they do not replace Opus Motion integration. Do not flatten or vendor duplicate copies. Review upstream licences and notices before dependency updates or redistribution.

## Additional sound and video toolchain
- Sound/audio skills: `skills/earshot`, `skills/real-sfx`, `skills/real-sound`.
- Video production and review skills: `skills/remotion-skills`, `skills/video-shotcraft`, `skills/watch-video`.
- OpenMontage integration: `tools/openmontage`.
- Their upstream sources are linked through the corresponding `third_party/` submodules; preserve attribution and check upstream licences before updates.

## Audio and video production layers
Keep voice narration, background music, sound effects, motion graphics, visual transitions and final composition as separate editable layers. Use ElevenLabs narration when requested, with the approved SONIX voice **Bunty - Punchy, Crisp and Reel King** (voice ID `FZkK3TvQ0pjyDmT8fzIW`). Do not generate alternatives or consume paid credits unnecessarily. Use the WebSoln Reel as the dedicated SFX reference. Remotion and FFmpeg are supported production tools. Keep editable source files and deliver a rendered MP4 when the host supports it.

## Production workflow and approvals
Research → ideas → topic approval → script → script approval → creative direction → storyboard → production → requested narration/BGM/SFX → rendering → QA → delivery → separate publishing approval. Never publish without explicit approval. Preserve approved scripts and existing footage. Classify existing footage as KEEP, REFINE or REBUILD; never rewrite or shorten approved material without permission.

## Quality assurance
Check hook strength, story continuity, natural Hinglish, factual accuracy, pacing/timing, subtitle-reference consistency, visual consistency, animation quality, SFX synchronization, voice clarity, brand identity, cover-page quality and final render integrity. Inspect the actual final render; distinguish PASS, FIXED, NOT VERIFIED and BLOCKED. Do not claim unperformed checks.

## Cross-platform portability
Keep skill instructions in portable Markdown. Target Claude, FreeBuff and ChatGPT without requiring unnecessary paid APIs or dependencies. Platform-specific installation support must be verified on each host; Markdown portability alone is not proof of native installation.

## Repository verification status
- The repository's nine upstream submodules were initialized and checked at their pinned commits by GitHub Actions.
- The corrected repository verification and specialist checks passed in workflow run [52122302174](https://github.com/SONIX-Developer/SONIX-Master/actions/runs/52122302174).
- The current `main` branch includes a later documentation-only update to `UPSTREAM_SKILL_AUDIT.md`; it does not change media, submodule pointers or production code.
- Passing automated checks do not prove that a complete Reel has been produced or passed final visual/audio QA. End-to-end production validation remains a separate milestone.

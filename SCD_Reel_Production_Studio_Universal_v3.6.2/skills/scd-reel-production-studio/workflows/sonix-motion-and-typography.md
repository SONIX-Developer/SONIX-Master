# SONIX Motion, Explainer and Typography Direction

## 1. Core direction
Create polished, energetic, visually clear SONIX reels. Every scene must communicate one idea immediately. Prefer a minimal, focused composition over a crowded motion-graphics showcase.

## 2. Official subtitle-reference treatment
- Subtitles are permitted and must follow the dedicated SONIX subtitle reference for typography, positioning, emphasis/highlighting, animation and presentation.
- Do not impose a blanket no-subtitles rule or substitute generic auto-caption styling for the approved treatment.
- Keep subtitles readable, synchronized and inside mobile-safe areas. Keep key-phrase overlays visually distinct from subtitles.

## 4B. Universal SONIX persistent reel header and key-phrase overlay (v3.6.2)

Apply this overlay system to every SONIX reel unless the user explicitly requests a different layout. Fixed placement: creator identity at top-left; completed-chapter counter at top-right. It is a persistent part of the composition, not a subtitle system. Implement it with the current host's native video/composition tools; do not assume a particular editor, framework, plugin, or API.

### Fixed top header
- **Top-right chapter counter:** show the number of chapters completed so far, in a compact, small, unobtrusive format (for example, `02 / 06`). Count a chapter as completed only after its final frame has played. Determine the total chapter count from the approved storyboard and keep the denominator stable throughout the reel. If the reel has no meaningful chapters, use a small completed-chapter count without inventing chapter divisions; ask only if a meaningful count is essential.
- **Top-left creator identity:** persistently display the approved SONIX avatar as a small circular image followed by the exact account name `SONIX_Developer`. Use the bundled `assets/sonix-anime-avatar.png` (or its identical official standalone copy) for SONIX projects. Preserve the asset and crop it cleanly; do not redraw, replace, or generate a different avatar. Keep the account label legible but visually secondary.
- **Thin progress track:** directly below the header row, draw one very thin horizontal progress line. The uncompleted portion is neutral grey; the completed portion fills smoothly from left to right in SONIX crimson `#9E263B` in proportion to the actual elapsed timeline. Start at 0%, finish at 100% on the final frame, and avoid jumps, resets, or chapter-based resets. Keep the line subtle and within mobile-safe margins.
- Keep all three header elements aligned to a consistent safe-area grid. They must remain visible throughout the reel, including transitions, scene changes, and CTA, without competing with the scene's focal content. Do not add a large banner, panel, border, or extra branding block around them. Use only a subtle backing treatment if footage makes legibility impossible.

### Key-phrase overlays alongside the subtitle system
- Display **only the single most important word or short phrase from the current sentence/beat**, positioned in the upper content area below the progress line. Use medium visual size: clearly readable on a phone, but distinctly smaller and less dominant than a hero title or main visual.
- Select the phrase for meaning, not mechanically from every sentence. It may be one keyword or a short phrase; keep this separate key-phrase overlay concise; it does not replace or disable the approved subtitle treatment.
- Synchronize the phrase to the relevant visual beat, then remove or replace it when that beat changes. Do not keep multiple previous phrases stacked on screen.
- Keep the phrase concise, high-contrast, and mobile-safe. Use the SONIX palette sparingly; crimson is an accent, not a requirement for every word.
- Some beats should show no phrase at all. Do not fill silence or empty space with text. Product/UI text that is genuinely part of a demonstrated interface may remain, but do not use it to reproduce dialogue.

### Universal implementation and validation
- Build the header, progress line, and phrase as reusable overlay components/layers in the host's available composition system. If the host cannot create reusable components, reproduce the same layout consistently in each scene from shared measurements/tokens. Do not hard-code a platform-specific API into this skill.
- Use normalized positions or responsive layout constraints, not device-specific pixel assumptions. Respect portrait safe areas, platform UI obstructions, and the chosen output aspect ratio.
- Derive progress from the reel's global timeline/duration, not individual scene duration. Derive chapter completion from approved chapter boundaries. Keep these values synchronized in preview and final render.
- If the host cannot render a persistent avatar/header or timeline-driven progress line, report that exact limitation and provide the closest editable implementation plan; do not claim it was completed or silently omit it.
- QA the first frame, a middle frame, chapter transitions, and final frame: confirm the avatar/name persist, chapter count advances only at completed chapter boundaries, grey/crimson progress is accurate and continuous, the phrase is only a keyword/short phrase at medium size, and any subtitles present follow the official SONIX subtitle reference.

## 3. Minimal visual hierarchy
- Use one clear focal point per scene: a person/avatar, product, interface, key object, or short headline.
- Keep the number of prominent elements low. Remove redundant labels, decorative badges, unnecessary icons, extra panels, and competing text.
- Show only the single key word or short phrase from the current sentence/beat, medium-sized in the upper content area below the persistent header/progress line. Never show the full sentence. Some beats remain text-free.
- Use scale, contrast, placement, alignment, and negative space to make the focal point immediately recognizable.
- Keep text concise, legible, and inside mobile-safe margins.
- Leave a scene text-free when the visual communicates the message without words.

## 4. Motion design
- Use one dominant movement and at most one or two supporting movements in a typical scene.
- Use motion to reveal, explain, transform, or guide attention—not to decorate empty space.
- Keep background motion restrained and subordinate to the focal subject.
- Use deliberate holds after important reveals. Avoid frantic cuts, constant zooms, repeated bounce-ins, random particles, excessive glow, and decorative HUD clutter.
- Motion can include kinetic titles, masked reveals, UI transitions, animated diagrams, counters, parallax, and motivated camera movement, but only where they directly serve the scene.

## 5. Preserve existing quality
Before edits, inspect the current reel/project and label each scene KEEP, REFINE, or REBUILD.
- KEEP: composition and animation already work; do not touch without reason.
- REFINE: preserve its core design and improve only pacing, focal hierarchy, composition, animation, or transitions.
- REBUILD: reserve for broken, confusing, or fundamentally unsuitable scenes.
Preserve approved assets, useful transitions, strong mockups, and working code. Avoid broad rewrites and unnecessary dependency changes.

## 6. CTA handwritten typeface
- Use **Kalam** for the handwritten creator-name/account-name treatment in the final CTA, as selected by the user.
- Official font family: [Kalam on Google Fonts](https://fonts.google.com/specimen/Kalam). Kalam is a static family with Light (300), Regular (400) and Bold (700) files; do not expect a variable-font binary.
- Canonical local asset: `assets/fonts/Kalam-Regular.ttf`; optional weights may be added as `Kalam-Light.ttf` and `Kalam-Bold.ttf`. Keep the upstream `assets/fonts/Kalam-OFL.txt` alongside the binaries.
- The font is licensed under the SIL Open Font License 1.1. Preserve the original copyright and licence text; do not rename the family or redistribute it under another licence.
- Load it from the local repository asset in the actual renderer (not a remote Google Fonts URL) and verify that the final CTA renders with Kalam. If the font cannot be loaded, mark the CTA typography BLOCKED rather than silently substituting another typeface.
- Use Kalam only for the approved handwritten creator-name/account-name treatment in the final CTA; retain Inter for primary typography.

## 7. Music preference
For future SONIX reels where music is requested, the preferred recurring direction is Documentary: curious, cinematic, modern electronic/ambient, subtle pulse, restrained tension, and gradual build. Prefer instrumental/no-vocal music and verify track-specific licensing. Never add music automatically. If the brief specifies no background music, keep the reel music-free.

## 8. QA
Check focal clarity, element count, negative space, text necessity and accuracy, mobile-safe margins, visual explanation clarity, motion restraint, scene rhythm, animation collisions, flicker, clipping, and preservation of scenes marked KEEP. Confirm the top-right completed-chapter counter, top-left bundled avatar plus `SONIX_Developer`, and thin grey-to-crimson global progress line persist across all frames and update correctly. Confirm the key phrase is a single word/short phrase in medium size, never a full sentence. Confirm that subtitles, when used, match the official SONIX subtitle reference and are not generic auto-caption styling. Fix only verified defects in a targeted pass.

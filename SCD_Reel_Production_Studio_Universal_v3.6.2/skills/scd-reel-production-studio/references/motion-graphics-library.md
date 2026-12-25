# Free Motion Graphics and Animation Library

This is a curated integration catalogue, not a claim that every package is preinstalled. **Opus Motion Library is mandatory for the primary motion-graphics integration on every code-produced reel.** Other libraries are supplementary only. Prefer MIT/Apache-licensed options and check the exact current licence, package version, asset-level terms, and host compatibility before use. Do not use Hyperframes.

## Primary library — Opus Motion Library
- Repository: https://github.com/GovinduSasanka/opus-motion-library
- Gallery/docs: https://govindusasanka.github.io/opus-motion-library/
- Listed as MIT-licensed and built for Remotion, React, SVG, and Three.js. Its own code is MIT; Remotion remains separately governed by the Remotion License. Its current project README lists 616 parameterised motions, 97 transitions, 148 styles, and 33 recipes (counts may change; inspect the live catalogue). It spans kinetic titles, charts, lower thirds, UI mockups, effects, characters, 3D, transitions, and ready-made compositions.
- Mandatory: use it first for reusable motion building blocks: kinetic titles, lower thirds, counters, animated charts, UI mockups, scene transitions, backgrounds, HUD details, 3D scenes, and social-video compositions.
- The agent must search, preview, integrate, import, render, and verify real library components as specified in `../workflows/opus-motion-integration.md`. If the host cannot do this, report a blocker and do not claim completion.
- Adapt the motion to SONIX palette, typography, copy, and scene purpose. Do not drop in a preset unchanged if its default colours, pacing, or effects conflict with the brief.
- Quick-start when a local Node 20+ environment and FFmpeg are actually available: clone the repository, run `npm install`, then `node cli/gen-registry.mjs`. Use `node cli/mgl.mjs suggest "kinetic typography product reel ivory crimson"` to discover options; `node cli/mgl.mjs list` to browse; `node cli/mgl.mjs info <motion-id>` to inspect props; and `node cli/mgl.mjs add <motion-id> --to <project-src>` to copy only selected source into the Remotion project. Check the repository README for current commands before running them.
- The repository includes an agent skill and MCP server. Use MCP when the current host supports it; otherwise use the documented CLI from a real project shell. Local stdio MCP is not automatically available in Claude.ai browser chat merely because this skill ZIP is imported.
- Use only its visual motion modules, recipes, styles, transitions, and rendering/export functions. Do not use its narrated-storyboard, local TTS, speech, or voice-related features in this visual-only package.
- Before integrating, inspect its README, AGENTS.md, package/CLI/MCP instructions, licence, dependency footprint, and exact install method. Install only in a supported workspace; never assume an MCP is already connected.

## Remotion-native components and examples
- Official resource index: https://www.remotion.dev/docs/resources
- Remocn: reusable production components and effects — inspect its current licence and integration notes.
- RemotionUI: motion-ready components and utilities — verify package licence/version.
- Remotion Bits: animated text, counters, transitions and effects — verify current repository licence before commercial reuse.
- Onda: open-source Remotion component library; verify exact release and licence before use.
- Use Remotion's own primitives for frame-accurate, deterministic animation. Avoid mixing multiple animation engines when Remotion interpolation is sufficient.

## Core free/open animation engines
| Library | Best use | Licence / caution |
|---|---|---|
| Motion (motiondivision/motion) — https://motion.dev/ | React animation, layout transitions, spring motion | MIT core; paid Motion+ extras are separate. |
| Anime.js — https://animejs.com/ | Kinetic typography, SVG paths, DOM/object timelines | MIT; confirm current major-version API. |
| React Spring — https://www.react-spring.dev/ | Natural spring-based movement and UI transitions | MIT. |
| Three.js — https://threejs.org/ | 3D scenes, camera movement, geometry, materials | MIT. |
| React Three Fiber — https://r3f.docs.pmnd.rs/ | Declarative Three.js scenes in React | MIT; check compatible versions. |
| pmndrs/postprocessing — https://github.com/pmndrs/postprocessing | Bloom, depth, vignette and screen-space effects | Zlib; keep effects restrained and readable. |
| dotLottie Web — https://github.com/LottieFiles/dotlottie-web | Render vector/Lottie animations as overlays | MIT player; each downloaded animation has its own licence. |
| Motion Canvas — https://motioncanvas.io/ | Timeline-driven vector explainers | MIT; separate authoring/render workflow from Remotion. |

## Asset and effects sourcing rules
- Prefer code-generated shapes, SVG, CSS, Canvas and Three.js effects when the visual can be authored directly.
- For Lottie/dotLottie assets, inspect the individual asset's licence and attribution terms; a free player does not make every animation free for unrestricted use.
- For fonts, textures, footage, sound effects, and downloaded templates, check the individual licence and attribution requirements. Never assume “free download” means unrestricted commercial use.
- Avoid assets marked premium, editorial-only, non-commercial, or requiring attribution if the intended use cannot satisfy their terms.

## Recommended motion vocabulary
- Typography: split-word/character reveals, masked line wipes, staggered word entrances, variable tracking, kinetic scale emphasis, outline-to-fill, clipping reveals, counter rolls, type-on paths.
- UI/product: browser/device frame assembly, cursor paths, click ripples, card stacks, perspective tilts, responsive morphs, dashboard data reveals, connector-line draws, scroll simulations.
- Transitions: match cuts, shape wipes, circular/iris reveals, masked push transitions, whip-pan used sparingly, parallax depth shifts, paper/card flips, light leaks only when motivated.
- Atmosphere: subtle grain, paper texture, soft shadows, gradient drift, restrained bloom, vignette, glass/refraction accents, fine-line geometry, ambient light sweeps.
- Character: subtle head turn/tilt, natural blink, eye-line change, mouth visemes only against user-supplied authorized dialogue audio, and restrained settling motion.

## SONIX styling preset
- Canvas: ivory `#F3EBDD` or warm beige `#E7D8C4` by default.
- Main type: carbon black `#171719`; supporting text: grey `#77777D`.
- Accent: crimson `#9E263B`; deep blocks: burgundy `#5A1E2A` and maroon `#3B101B`; white `#FFFFFF` for contrast.
- Use soft, physically consistent shadows and clear depth ordering. Avoid neon-red overload, excessive glow, random particles, constant camera shake, and effects that obscure copy.

## Quality standard: designed, not preset-stacked
Every effect must have a job: attract attention, reveal hierarchy, explain a relationship, show product evidence, create continuity, or land the CTA. Use a maximum of one dominant effect and one or two supporting motions per focal beat. Vary timing intentionally, preserve short still holds, and inspect the rendered frames for clipping, aliasing, flicker, unreadable type, and inconsistent easing.

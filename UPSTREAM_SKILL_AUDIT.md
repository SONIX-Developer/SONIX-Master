# SONIX Upstream Skill Audit

This audit records the nine exact upstream revisions pinned by `.gitmodules`, the upstream instruction files inspected, their intended scope, and how SCD coordinates overlapping capabilities. It is an instruction/source audit, not a claim that every upstream feature has passed runtime or visual QA.

## Pinned submodules and inspected scope

| Submodule | Pinned revision | Inspected upstream material | Intended role / boundary |
|---|---|---|---|
| `vendor/cinetic` — [Cinetic](https://github.com/Leonxlnx/cinetic) | `3f7836b6b7b49f09c4b9768d8930b1ca8004164b` | README, `skills/cinetic-studio/SKILL.md`, effects and launch references | Creative direction, motion-design craft, music-led edit principles and review. Supplementary; SCD owns the project workflow and Opus Motion remains mandatory. |
| `vendor/opus-motion-library` — [Opus Motion Library](https://github.com/GovinduSasanka/opus-motion-library) | `7bde15aa904671fb0a1a06c2d88e7012dbab2069` | README, `AGENTS.md`, `.claude/skills/opus-motion/SKILL.md`, CLI/package manifest and integration guidance | Canonical reusable motion catalogue and actual source integration for code-produced SONIX reels. Read AGENTS, choosing and integration docs before selecting, previewing, adding and rendering motions. |
| `vendor/motionmaxxing` — [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | `8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c` | README, `SKILL.md`, runtime and lint/render scripts, sound-sync reference | Specialist GSAP timing, art direction and render critique. Its ElevenLabs voice workflow overlaps with SONIX narration; use the approved Bunty voice instead of inventing a second voice identity. Does not replace Opus Motion. |
| `third_party/clipwing-skills` — [Clipwing Skills](https://github.com/Clipwing/skills) | `edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e` | README, `skills/real-sfx/SKILL.md`, setup scripts and references | Real recorded SFX selection and frame-accurate placement. Requires a configured local licensed sound library; no personal pack is bundled in SONIX. The skill reports measurement-based review and does not claim it can hear. |
| `third_party/earshot` — [Earshot](https://github.com/Leonxlnx/earshot) | `613c86743cc912c1dbbbf7a8c54ac472184b5b05` | README, `pyproject.toml`, `docs/TESTING.md`, SFX/validation docs | Sound-effect catalogue, sound construction and audio analysis. Complements Real SFX when a suitable recorded sound is absent or sound construction is approved. Fast tests intentionally exclude model-dependent listening features. |
| `third_party/video-shotcraft` — [VideoShotCraft](https://github.com/Vincentwei1021/video-shotcraft) | `ab34074c46f78e9bce3ea8455203d5c684f136eb` | README, `SKILL.md`, SFX source utility and tests, sound-design references | Shot-card vocabulary, SFX sourcing/alignment and BGM selection. Use its SFX source utility as a sourcing route, not as a competing full production pipeline. |
| `third_party/remotion-skills` — [Remotion Agent Skills](https://github.com/remotion-dev/skills) | `2d814248b8204fd4ee081ec67a8d334f020a3b88` | README, `remotion-best-practices/SKILL.md`, create/captions/integration references | Official Remotion implementation guidance. Use for framework-specific code and rendering conventions; SCD remains the production director and QA authority. |
| `third_party/openmontage` — [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | `cdf36a075870201b164c1d865c00dbf7243c9ac0` | README, skill catalogue, relevant ElevenLabs/TTS, music, sound-effects, FFmpeg, Remotion, GSAP and video-edit skill definitions | Broad production toolkit. Select only task-relevant skills; do not load the whole catalogue indiscriminately. Its repository declares AGPL-3.0: review obligations before copying or incorporating its code into a distributed product. |
| `third_party/watch-video` — [Watch Video](https://github.com/TomGranot/watch-video) | `9492ba334de083ba0d74a5bbac18ae6a20ace500` | README, `INSTALL.md`, `skills/watch-video/SKILL.md`, runtime smoke-test instructions | Read-only source-video inspection, captions, timestamped frames and evidence-based comparison. It does not edit, render, grade or generate videos. |

## Conflict and overlap decisions

1. **Production orchestration:** SCD Reel Production Studio is the canonical workflow, approval, preservation, credit-control and final-QA authority.
2. **Motion:** Opus Motion is mandatory for code-produced SONIX reels. Cinetic and Motionmaxxing provide complementary creative/timing techniques; neither can claim to replace actual Opus Motion source integration.
3. **Narration:** ElevenLabs voice `Bunty - Punchy, Crisp and Reel King`, ID `FZkK3TvQ0pjyDmT8fzIW`, is the SONIX default. Motionmaxxing or OpenMontage voice/TTS recommendations do not silently change this.
4. **SFX:** Clipwing Real SFX is the preferred real-recording workflow when a suitable licensed local sound pack is configured. Earshot is the alternate catalogue/build/analysis tool. VideoShotCraft is a sourcing/alignment specialist. Do not run multiple SFX pipelines on the same cue list or double sounds already baked into a render.
5. **Music:** Cinetic, VideoShotCraft and OpenMontage each contain music-related guidance/tools. SCD's approved SONIX Documentary direction and the user's current brief determine the music treatment. Verify the exact track licence and keep music on a separate track.
6. **Video inspection:** Watch Video is analysis-only; it is not a render or editing tool. Use it for source/output inspection where local execution is available.
7. **Framework implementation:** Remotion skills provide framework guidance; Opus supplies actual motion components; SCD owns the scene-level design and proof/QA process.
8. **OpenMontage scope/licensing:** Its wide skill catalogue duplicates many specialised capabilities already represented by the other submodules. Select only the exact skill needed for a task, and check its AGPL-3.0 licence before incorporating code into distributed work.

## Verification state

- All nine submodule declarations and pinned SHAs are recorded in `.gitmodules`.
- GitHub Actions successfully initialized and checked all nine submodules recursively in CI. The repository verifier confirmed each checkout was present and at its pinned commit.
- Kalam Regular was downloaded from the pinned Google Fonts revision, its TTF header and size were checked, its SIL OFL 1.1 licence was validated, and both files were committed to `main` in commit `1361c4bfe6af893c7900c525ffafcaafa027ee00`.
- The first verification attempts exposed two incorrect verifier assertions; those were corrected in commits `71f78743` and `b1ef8223`. The corrected repository verification and baseline toolchain checks passed in workflow run [52122296968](https://github.com/SONIX-Developer/SONIX-Master/actions/runs/52122296968).
- That workflow run is still executing the Opus Motion dependency/typecheck/library-build/CLI tests. Cinetic/Motionmaxxing, Clipwing Real SFX, Earshot, VideoShotCraft and Watch Video checks follow in the same job. A second run for the latest commit is queued: [52122302174](https://github.com/SONIX-Developer/SONIX-Master/actions/runs/52122302174).
- Static source/instruction inspection is recorded above. A passing CLI/typecheck/test suite does not prove a finished SONIX reel is visually or sonically approved.
- Full reel integration still requires an actual Remotion host composition, selected motion IDs imported into that composition, actual voice/music/SFX assets, a proof render, frame inspection and final audio listening QA.
- Clipwing Real SFX cannot be considered fully configured until a licensed sound library is supplied and indexed.
- OpenMontage's full desktop/provider workflow is not exercised by the headless verification job.

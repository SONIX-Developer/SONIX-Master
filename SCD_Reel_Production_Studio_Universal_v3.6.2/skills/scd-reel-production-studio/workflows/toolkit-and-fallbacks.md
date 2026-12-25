# Toolkit and Fallbacks

Mandatory first motion dependency: integrate the actual Opus Motion Library into the Remotion project using `opus-motion-integration.md`. Then use, in order:
1. Native tools available in the current host (including the user's existing Remotion and FFmpeg workflow when actually connected).
2. Existing user assets and code-authored graphics.
3. Supplementary free motion-graphics libraries catalogued in `../references/motion-graphics-library.md`.
4. Verified browser/local rendering with a short proof.
5. External visual-generation services only when needed and approved.

Before choosing a renderer or supplementary library, verify current licence, compatibility, install size, export support, codecs, file access, memory/runtime constraints, watermarking, and credit requirements. Do not assume every listed library is installed. Add only what the current scene needs; avoid dependency bloat. Never use Hyperframes in this workflow.

This is a visual-only package. It contains no voice-narration, TTS, speech-generation, or voice-cloning tools/workflows. Optional music/SFX are separate and only used when requested. Lip-sync guidance applies only to user-supplied authorized audio; see `avatar-lipsync.md`.

If Opus Motion cannot be accessed or integrated, stop and report that the mandatory gate is blocked; do not silently substitute another library. If no verified render path exists, provide the approved on-screen copy, storyboard, motion plan, asset plan, and editable source where possible; state that final video export and/or QA remains incomplete.

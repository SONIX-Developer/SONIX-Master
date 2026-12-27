# SONIX Narration, Music and SFX Production

## Approved narration voice

Verified in the connected ElevenLabs Voice Library:

- **Official display name:** `Bunty - Punchy, Crisp and Reel King`
- **Voice ID:** `FZkK3TvQ0pjyDmT8fzIW`
- **Provider:** ElevenLabs
- **Language:** Hindi (`hi`)
- **Voice profile:** young male; standard Hindi accent; expressive/excited; social-media use case.
- **Use:** default SONIX narration voice for Hindi/Hinglish Reels unless the user explicitly approves a change.

Before generating speech, search the connected ElevenLabs workspace/library for the exact name and ID. If the voice is unavailable or the returned ID differs, stop and report the mismatch; never substitute a similarly named voice without approval. The voice ID is configuration metadata, not proof that generation has run.

## Narration workflow

1. Lock the approved Hinglish script and pronunciation/number-writing rules.
2. Prepare one final narration text with natural pauses, emphasis and pronunciation notes.
3. Use the approved Bunty voice ID above and a suitable Hindi-capable ElevenLabs speech model available in the connected account.
4. Generate one controlled narration take by default. Do not create multiple alternatives unless requested or the first output has a verified material defect.
5. Inspect the returned audio duration and file integrity; listen to the actual audio where playback is available. Check pronunciation, pacing, clipping, pauses, emphasis and consistency.
6. Preserve the original narration file. Any cleanup or timing edit must be non-destructive.
7. If a generation fails, inspect the job/output before retrying. Do not repeat a potentially credit-consuming request blindly.

## Music

- Preferred recurring direction when the user requests music: **Documentary** — curious, cinematic, modern electronic/ambient, restrained pulse, controlled tension and gradual build.
- Prefer instrumental/no-vocal music so narration remains intelligible.
- Check the exact track's licence, attribution, platform and commercial-use terms before use.
- Do not add music automatically when the brief says no music or does not request an audio bed.

## Sound effects

- Use `references/Reference_Reel_05_WebSoln_SFX.mp4` as the primary SONIX SFX reference for sound character, sync, visual pops, accents and transitions.
- Prefer real, appropriately licensed recorded SFX when a suitable asset exists. A synthesis-capable sound tool may be used when explicitly requested or when no suitable recording exists and its use is approved.
- Every sound must be motivated by a visible action or narrative beat. Align transient peaks to the actual frame/action; avoid decorative or repetitive whooshes.
- Keep SFX separate from narration and music until the final mix. Avoid doubling sounds already baked into source footage or generated motion assets.

## Mix and final audio QA

- Keep narration intelligible and dominant over music and effects.
- Automate music under speech; use brief intentional gaps where they improve clarity.
- Check peak clipping, loudness consistency, noise, abrupt cuts, phase issues, channel layout and sync drift.
- Confirm that SFX land on the intended visual frames and do not obscure speech.
- Keep source stems (voice, music, SFX) and the final mixed track separately where the toolchain permits.
- Record source/licence, tool, settings, generation count and any known credit cost in the production ledger.
- Inspect the exported MP4's audio stream with FFprobe and listen to the final mix when playback is available. If listening is unavailable, state that limitation; waveform/metadata inspection alone is not listening QA.

## Conflict rule

This workflow is subordinate to the latest approved user brief and the governing SCD Reel Production Studio workflow. No specialist skill may silently disable narration, music or SFX. Resolve conflicting tool recommendations using `SONIX_SKILL_CONFLICT_RESOLUTION.md`.

# SONIX Skill Conflict Resolution

## Authority and precedence

When instructions from SONIX skills, submodules, references, tools, or agent defaults overlap or contradict one another, apply this order:

1. **The user's latest explicit project instruction and approved brief** govern the requested outcome, subject to platform safety, legal, and licensing constraints.
2. **SCD Reel Production Studio** is the governing production skill for production workflow, creative approvals, asset preservation, credit discipline, technical integration, and QA. When a lower-level skill conflicts with SCD, follow SCD and record the conflict.
3. **SONIX-specific approved brand and reference rules** govern SONIX identity, avatar, palette, typography, subtitle treatment, persistent overlays, covers, and reference roles, provided they do not conflict with SCD's operating and safety requirements.
4. **Specialist skills and submodules** provide techniques only within the boundaries above. They cannot silently override the governing workflow or user-approved SONIX rules.
5. **Agent/tool defaults** are lowest priority and must never override project instructions.

A later user instruction may explicitly change an earlier user-approved project preference. Do not infer approval from silence.

## Conflict-handling procedure

For every material overlap or contradiction:

1. Identify the exact conflicting instructions and their source files/sections.
2. Classify the conflict as:
   - **Direct contradiction:** both instructions cannot be followed simultaneously.
   - **Overlap/duplication:** multiple skills prescribe the same task.
   - **Scope collision:** a skill attempts to control work outside its intended domain.
   - **Capability mismatch:** an instruction requires a tool, runtime, asset, or integration that is unavailable or unverified.
3. Apply the precedence order above. For direct contradictions, the higher-priority instruction wins.
4. For overlap, select one canonical owner for the task; use other skills only for complementary details. Avoid duplicate generations, duplicate edits, and competing implementations.
5. For scope collisions, keep each skill within its declared specialty and let SCD coordinate the production pipeline.
6. For capability mismatches, do not simulate success or silently substitute. Mark the requirement BLOCKED or NOT VERIFIED, state the missing dependency, and ask for the required environment or approval.
7. Record the resolution in the production plan or QA report: conflict, sources, governing rule, decision, and any remaining limitation.
8. Do not edit or weaken a governing skill merely to make a lower-priority skill appear compatible. Any permanent change to SCD itself requires explicit user approval.

## SONIX narration and audio production

Narration and audio are fully supported parts of SONIX production. No skill, submodule, or agent default may impose a blanket prohibition on narration, TTS, voice generation, SFX, background music, audio editing, or mixing.

For SONIX:
- Use the approved ElevenLabs voice in `SCD_Reel_Production_Studio_Universal_v3.6.2/skills/scd-reel-production-studio/workflows/sonix-audio-production.md`.
- Keep narration, music and SFX as separate editable tracks.
- Use the WebSoln reference for SFX character, timing, and visual/audio accents.
- Use the approved music direction only when music is requested; check track licensing and usage terms.
- Follow SCD's approval, credit-control, and QA procedures. Never generate unnecessary alternative takes.
- If a provider or tool is unavailable, report the specific limitation and use a compatible, approved alternative only when it preserves the brief.

A lower-level skill may recommend a different voice, music workflow, sound source, or audio renderer. Resolve it through the normal precedence procedure and the user's latest approved SONIX brief; do not allow any skill to silently disable an audio layer.

## Motion integration boundary

SCD makes the actual Opus Motion Library mandatory for code-produced reels. A different motion skill may supplement the workflow, but cannot replace Opus Motion or claim equivalent integration. Follow SCD's Opus Motion integration gate: inspect upstream instructions, search and preview real motions, integrate actual source modules, import them into the composition, render a proof, and inspect the result. If the environment cannot do this, report BLOCKED rather than claiming completion.

## Verification and reporting

- A repository pointer or pinned commit is not an initialized submodule.
- A skill inventory or README review is not a runtime test.
- A successful import is not proof of correct visual output.
- A preview is not a verified final export.
- Mark every check PASS, FIXED, NOT VERIFIED, or BLOCKED, with evidence.
- Never claim all skills or integrations are production-ready without end-to-end evidence.

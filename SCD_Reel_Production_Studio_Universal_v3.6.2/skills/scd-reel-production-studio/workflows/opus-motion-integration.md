# Mandatory Opus Motion Integration Gate

This workflow is required for every code-produced reel. It is not satisfied by describing the library, linking its gallery, or hand-authoring similar effects.

## 1. Access check
- Confirm a real Remotion project path and either a usable shell/CLI or a connected Opus Motion MCP server.
- If neither exists, stop before full production. Explain exactly what is missing (project filesystem, shell, MCP connection, or runtime) and ask for access to a compatible workspace.
- Never claim that Claude.ai browser chat can run local CLI or local stdio MCP unless the host explicitly exposes that capability.

## 2. Inspect and select
- Read the current official repository instructions, especially `AGENTS.md`, `README.md`, `docs/CHOOSING.md`, and `docs/INTEGRATION.md` where present.
- Check current runtime requirements, library licence, Remotion licence, dependency footprint, and supported integration path.
- Use the current CLI or MCP to search for scene-relevant motions and recipes. Inspect props and preview candidates.
- Create a short selection record: scene, motion ID, purpose, important props, and reason for selection.

## 3. Integrate actual source
- Prefer adding only selected modules, not importing the entire catalogue.
- Use the documented CLI (`mgl add`) or MCP `add_to_project` equivalent.
- Confirm the selected source files exist under the Remotion project and import them from the reel's actual composition/components.
- Adapt palette, text, dimensions, timing, easing, and composition. The SONIX palette and approved reference profile remain authoritative.
- Do not use narrated-storyboard, TTS, speech, or voice-generation features.

## 4. Render and verify
- Render a short proof first, then inspect representative frames for layout, legibility, timing, flicker, clipping, and visual consistency.
- Render the final output only after the proof passes and the user has approved the direction where required.
- Verify source imports and rendered output. If the selected components are unused, missing, or fail to render, integration is not complete.

## 5. Report
Include:
- Opus Motion repository/version or commit inspected.
- Motion IDs/recipe IDs selected.
- Source modules added and the composition files importing them.
- Scenes using each module.
- Proof/final render checks completed and any unresolved issue.

## 6. Failure policy
If the host cannot access the library, cannot install compatible dependencies, or cannot render the integrated source, report the blocker plainly. Do not silently replace Opus Motion with CSS-only animations, another library, a template service, or an imitation. Ask the user to provide a supported project environment or explicitly approve a revised workflow. The mandatory requirement remains unmet until real Opus Motion components are integrated and verified.

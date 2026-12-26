# SONIX Sound-Production Skills

Three tools from the supplied reference are represented here:

| Skill / resource | Purpose | Local path |
|---|---|---|
| Real SFX (Clipwing) | Place and balance real sound effects against motion-video events while preserving voice and music. | [real-sfx](real-sfx/SKILL.md) |
| Earshot | Agent instructions for creating and evaluating sound effects through the Earshot CLI. | [earshot](earshot/SKILL.md) |
| Real Sound | A structured soundtrack workflow for code-made films, including sourcing, licence checks, mixing, QA and credits. | [real-sound](real-sound/SKILL.md) |
| Openverse (resource, not a skill) | Search for openly licensed media and verify the licence and attribution for each selected item. | [Openverse guide](../references/audio-sourcing/OPENVERSE.md) |

## Upstream source preservation

The skill directories above are symbolic links into pinned Git submodules. This keeps the upstream files, scripts, templates, references and bundled resources intact instead of copying or modifying third-party source.

Clone with submodules:

```bash
git clone --recurse-submodules https://github.com/SONIX-Developer/SONIX-Master.git
```

If the repository is already cloned:

```bash
git submodule update --init --recursive
```

Upstream repositories:
- Clipwing Real SFX: https://github.com/Clipwing/skills
- Earshot and Real Sound: https://github.com/Leonxlnx/earshot
- Openverse: https://github.com/WordPress/openverse

## Runtime prerequisites and limits

- **Real SFX:** Python 3.9+ and FFmpeg/ffprobe. Node.js is needed only for the optional bundled UI-sound package. Run `python scripts/setup.py check` from the skill directory before use. Configure a sound library you have permission to use. The upstream skill cannot hear audio; human listening remains part of QA.
- **Earshot:** Python 3.10+. Install the package separately from its Git repository: `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`. The base tool runs on CPU. Listening features are optional and require additional packages and model downloads; install those only when needed.
- **Real Sound:** Uses the Earshot Python package and the dependencies documented by its upstream skill. Follow its process and licence gates; do not treat unverified audio as cleared for use.

These repository changes add the skill sources and instructions. They do not install Python packages, FFmpeg, Node.js, MCP servers or desktop-agent plugins on a user's machine.

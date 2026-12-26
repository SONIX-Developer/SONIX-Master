# SONIX Video Toolchain Setup

This adds source code and agent instructions to the repository. System software must be installed on the computer that will run and render videos.

## 1. Initialize source repositories

~~~bash
git submodule update --init --recursive
~~~

Or clone everything:

~~~bash
git clone --recurse-submodules https://github.com/SONIX-Developer/SONIX-Master.git
~~~

## 2. Install system prerequisites

Required: Python 3.10+ with venv/pip; Node.js 18+ with npm/npx; FFmpeg and ffprobe on PATH; Git.

**Windows:** Install Python 3.12 from https://www.python.org/downloads/windows/ and Node.js LTS from https://nodejs.org/en/download/. Install FFmpeg from https://ffmpeg.org/download.html and add its bin directory to PATH. Open a new PowerShell window.

**macOS:** Homebrew command: brew install python@3.12 node ffmpeg git

**Ubuntu/Debian:** Run sudo apt update, then sudo apt install -y python3 python3-venv python3-pip nodejs npm ffmpeg git. Verify Node is 18+; use current Node LTS from nodejs.org if distro packages are older.

## 3. Verify

From the repository root, run:

~~~bash
python tools/video-toolchain/check_environment.py
~~~

Use python3 where needed. This checker is read-only; it does not install software or modify PATH.

## 4. Tool setup

### VideoShotCraft
Source: https://github.com/Vincentwei1021/video-shotcraft
Full source: third_party/video-shotcraft. Skill entry: skills/video-shotcraft/SKILL.md. Includes shot recipes, demos, references, templates and assets. Follow its own production workflow. Apache-2.0.

### Remotion
Official skill set: third_party/remotion-skills, exposed through skills/remotion-skills. To create a separate video project (do not scaffold over SONIX-Master):

~~~bash
npx create-video@latest --yes --blank --skills projects/remotion-reel
cd projects/remotion-reel
npm run dev
~~~

Install Remotion packages inside that generated project. Review current commercial licensing at https://www.remotion.dev/license.

### FFmpeg
FFmpeg and ffprobe are external system binaries, not vendored here. Verify with ffmpeg -version and ffprobe -version. Remotion's npx ffmpeg helper has limited codecs; SONIX analysis and post-production require a normal FFmpeg/ffprobe install.

### OpenMontage
Source: https://github.com/OpenMontageInc/OpenMontage
Full source: third_party/openmontage; entry: tools/openmontage. It has its own AGENTS.md, AGENT_GUIDE.md, pipelines, tool registry and operating contract. Those instructions are scoped to this subproject, not SONIX root instructions. Read its README and review its Makefile before running make setup; that creates a Python virtual environment, installs Python requirements and Remotion composer dependencies, and may cache optional tools. Providers may need accounts/API keys/paid usage; never commit secrets. AGPL-3.0; kept separate.

### watch-video
Source: https://github.com/TomGranot/watch-video
Skill: skills/watch-video/SKILL.md. Requires Python 3.10+, FFmpeg/ffprobe and Pillow in its private virtual environment. Public URL support additionally uses yt-dlp. After submodules are initialized:

~~~bash
python skills/watch-video/scripts/setup_runtime.py
python skills/watch-video/scripts/run.py smoke-test
~~~

On Windows, use py if needed. Pass its smoke test before relying on analysis.

## 5. Final checks
- [ ] Submodules initialized.
- [ ] Python 3.10+, Node 18+, npm/npx detected.
- [ ] FFmpeg and ffprobe detected.
- [ ] VideoShotCraft and Remotion skills resolve.
- [ ] watch-video smoke test passes.
- [ ] OpenMontage remains isolated with its license.
- [ ] No API keys, caches, virtual environments or renders committed.

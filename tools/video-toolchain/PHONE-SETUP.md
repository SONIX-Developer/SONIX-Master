# Using SONIX-Master from an Android phone

You do not need to install Python, Node.js or FFmpeg on your Galaxy phone. The repository includes a GitHub Codespaces development-container configuration that provisions those tools in a cloud Linux environment.

## Open the cloud workspace

1. Sign in to GitHub in your phone's browser.
2. Open the SONIX-Master repository: https://github.com/SONIX-Developer/SONIX-Master
3. Open the **Code** menu and choose the **Codespaces** tab.
4. Create a codespace on the `main` branch.
5. Wait for the container to build. The configuration in `.devcontainer/` installs Node.js 20, Python 3, FFmpeg/ffprobe and Git, then initializes the pinned submodules.
6. Open the integrated terminal in the browser editor and run:

~~~bash
python3 tools/video-toolchain/check_environment.py
~~~

The cloud workspace is the computer that runs the tools; your phone is only the screen and controller. Keep a stable internet connection. A larger or long-running render may use substantial cloud compute and storage.

## Codespaces usage and costs

GitHub provides a monthly included Codespaces quota on eligible personal plans. Usage beyond the included quota can incur charges if billing is enabled. Check your account's current quota and spending limit before creating or keeping a codespace running. Stop the codespace when you finish, and delete it when you no longer need its cloud storage.

Official guidance:
- https://docs.github.com/en/codespaces/about-codespaces/what-are-codespaces
- https://docs.github.com/en/codespaces/about-codespaces/codespaces-features
- https://docs.github.com/en/codespaces/quickstart

## What this does not mean

- It does not install software on Android or turn the phone into a desktop workstation.
- It does not guarantee every video workflow can render within the included cloud quota.
- It does not automatically install every optional provider, API key or project-specific dependency used by OpenMontage or other upstream tools.
- Run each selected skill's own setup and smoke test before relying on it.

Never put API keys or passwords in repository files or terminal commands that will be committed.

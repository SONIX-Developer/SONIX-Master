# Cloud development image for SONIX-Master.
# Node.js 20 is provided by the official Dev Containers image.
# Python and FFmpeg are installed in the cloud container, not on the user's phone.
FROM mcr.microsoft.com/devcontainers/javascript-node:1-20-bookworm

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       ffmpeg \
       python3 \
       python3-venv \
       python3-pip \
       git \
       ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspaces/SONIX-Master

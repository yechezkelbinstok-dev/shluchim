#!/bin/bash
# Runs on a fly.io render machine (image mcr.microsoft.com/playwright:v1.63.0-noble, the same Chromium build as the
# local renders): ffmpeg and the playwright module, then the render server (server.py) on :8080.
set -e
cd /app
command -v python3 >/dev/null || (apt-get update -q && apt-get install -y -q python3)
command -v ffmpeg >/dev/null || (apt-get update -q && DEBIAN_FRONTEND=noninteractive apt-get install -y -q --no-install-recommends ffmpeg)
[ -d node_modules/playwright ] || (npm init -y >/dev/null && npm i -s playwright@1.63.0)
exec python3 -u /app/server.py

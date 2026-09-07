#!/usr/bin/env bash
# Bootstrap video-use di VM Cowork. Aman dijalankan berulang kali.
# Dipakai otomatis oleh skill "video-use" tiap sesi baru.
set -e
REPO="$HOME/Developer/video-use"
ENVFILE="$HOME/mnt/SYSTEM UNDER PRESSURE/_tools/video-use-credentials.env"

mkdir -p "$HOME/Developer"
if [ -d "$REPO/.git" ]; then
  git -C "$REPO" pull --ff-only >/dev/null 2>&1 || true
else
  git clone --depth 1 https://github.com/browser-use/video-use.git "$REPO" >/dev/null 2>&1
fi

cd "$REPO"
[ -d .venv ] || uv venv .venv >/dev/null 2>&1
.venv/bin/python -c "import numpy, PIL, requests" >/dev/null 2>&1 || \
  uv pip install --python .venv/bin/python requests numpy pillow >/dev/null 2>&1

# API key bertahan di disk D:, bukan di VM yang hilang tiap sesi
if [ -f "$ENVFILE" ]; then cp "$ENVFILE" "$REPO/.env"; chmod 600 "$REPO/.env"; fi

echo "video-use siap di $REPO"
[ -s "$REPO/.env" ] && echo "ElevenLabs key: terpasang" || echo "ElevenLabs key: BELUM ADA"
command -v ffmpeg >/dev/null && echo "ffmpeg: ok" || echo "ffmpeg: HILANG"

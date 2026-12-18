#!/usr/bin/env bash
set -euo pipefail

install -Dm755 structured.py "$HOME/.local/bin/structured-app"
install -Dm644 structured.desktop "$HOME/.local/share/applications/structured-app.desktop"
install -Dm644 "structured.png" "$HOME/.local/share/icons/hicolor/256x256/apps/structured.png"
#hope it is working
echo "Installed. Launch 'Structured' from your app launcher."

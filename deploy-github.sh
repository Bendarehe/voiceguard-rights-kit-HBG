#!/usr/bin/env bash
set -euo pipefail

REMOTE_URL="${1:-https://github.com/Bendarehe/voiceguard-rights-kit-HBG.git}"

if ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI (gh) est requis : https://cli.github.com/" >&2
  exit 1
fi

if ! gh auth status >/dev/null 2>&1; then
  echo "Authentifiez-vous d'abord avec : gh auth login" >&2
  exit 1
fi

if [ ! -d .git ]; then
  git init
  git branch -M main
  git add .
  git commit -m "feat: initial VoiceGuard Rights Kit"
fi

if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "$REMOTE_URL"
fi

git push -u origin main

echo "Repo publié. Le workflow Docs publie GitHub Pages si Pages est activé en mode GitHub Actions."

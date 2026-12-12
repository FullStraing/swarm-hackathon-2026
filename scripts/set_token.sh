#!/usr/bin/env bash
# Prompts for the Space Race team token (sr-...) without echoing it and writes .env.
set -euo pipefail
cd "$(dirname "$0")/.."
printf 'Paste your Space Race team token (sr-...), then press Enter: '
read -rs TOKEN
echo
if [[ ! "$TOKEN" =~ ^sr- ]]; then
  echo "That does not look like an sr- token. Nothing saved." >&2
  exit 1
fi
printf 'SPACERACE_API_TOKEN=%s\nSPACERACE_BASE=https://space-race.durableintel.com\n' "$TOKEN" > .env
chmod 600 .env
echo "Saved to .env (gitignored). You can close this tab."

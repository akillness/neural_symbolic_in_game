#!/usr/bin/env bash
# Deploy the live commit-gate dashboard as the production site (D-068).
#
# Site layout (identical to the local run guide, so every relative path is unchanged):
#   dist/dashboard/   game-track/web/dashboard/   (root "/" redirects here)
#   dist/public/      the public-safe Godot Web export from scripts/build_godot_web.sh
#   dist/paper/       the checked English and Korean manuscripts
#   vercel.json       game-track/web/vercel.dashboard.json (outputDirectory = dist, so Vercel's
#                     "public/ if it exists" default cannot swallow the dashboard)
#
# Presentation-only: the dashboard consumes the game's one-directional postMessage mirror and
# has no channel back into the game. Deploying it promotes no research, G4, or G6 status.
#
# Usage: scripts/deploy_vercel_dashboard.sh [--dry-run]
#   Requires a logged-in Vercel CLI (`vercel whoami`) with access to the project below.
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WEB="$PROJECT_ROOT/game-track/web"
VERCEL_PROJECT="${VERCEL_PROJECT:-sealed-lighthouse-trace-rpg}"
VERCEL_SCOPE="${VERCEL_SCOPE:-akillness-projects}"
DRY_RUN=0
case "${1:-}" in
  "") ;;
  --dry-run) DRY_RUN=1 ;;
  *) echo "Usage: $0 [--dry-run]" >&2; exit 2 ;;
esac
if [[ "$#" -gt 1 ]]; then
  echo "Usage: $0 [--dry-run]" >&2
  exit 2
fi

EN_PDF="$PROJECT_ROOT/paper/latex/venues/fdg/main.pdf"
KO_PDF="$PROJECT_ROOT/paper/latex/venues/fdg/main_ko.pdf"
[[ -s "$EN_PDF" ]] || EN_PDF="$PROJECT_ROOT/paper/latex/en/main.pdf"
[[ -s "$KO_PDF" ]] || KO_PDF="$PROJECT_ROOT/paper/latex/ko/main.pdf"

if [[ ! -s "$EN_PDF" ]]; then
  echo "Missing en manuscript; run make -C paper/latex check before deployment." >&2
  exit 1
fi
if [[ ! -s "$KO_PDF" ]]; then
  echo "Missing ko manuscript; run make -C paper/latex check before deployment." >&2
  exit 1
fi

# Ignored export files may predate source edits. Always build the current game,
# including for a dry run, before recording the exact bytes to be published.
echo "== Building the current Web export on a disposable copy" >&2
"$PROJECT_ROOT/scripts/build_godot_web.sh"

STAGE="$(mktemp -d "${TMPDIR:-/tmp}/sealed-lighthouse-dashboard-site.XXXXXX")"
trap 'rm -rf "$STAGE"' EXIT
mkdir -p "$STAGE/site/dist/paper"
rsync -a --exclude vercel.json "$WEB/public/" "$STAGE/site/dist/public/"
rsync -a --exclude screenshots --exclude 'README*' "$WEB/dashboard/" "$STAGE/site/dist/dashboard/"
if [[ -f "$WEB/npc-byok.js" ]]; then
  cp "$WEB/npc-byok.js" "$STAGE/site/dist/public/npc-byok.js"
  cp "$WEB/npc-byok.js" "$STAGE/site/dist/dashboard/npc-byok.js"
fi
cp "$EN_PDF" "$STAGE/site/dist/paper/en.pdf"
cp "$KO_PDF" "$STAGE/site/dist/paper/ko.pdf"
cp "$WEB/vercel.dashboard.json" "$STAGE/site/vercel.json"

echo "== Staged site receipts"
(cd "$STAGE/site" && find . -type f | sort | while read -r f; do
  printf '%s  %s  %s\n' "$(shasum -a 256 "$f" | cut -c1-64)" "$(wc -c < "$f" | tr -d '[:space:]')" "$f"
done)

if [[ "$DRY_RUN" == 1 ]]; then
  echo "== Dry run: not deploying"
  exit 0
fi

echo "== Linking $VERCEL_PROJECT ($VERCEL_SCOPE) and deploying to production"
vercel link --yes --project "$VERCEL_PROJECT" --scope "$VERCEL_SCOPE" --cwd "$STAGE/site" >/dev/null
vercel deploy --prod --yes --scope "$VERCEL_SCOPE" --cwd "$STAGE/site"

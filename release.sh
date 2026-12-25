set -euo pipefail
cd "$(dirname "$0")"
V="${1:?usage: bash release.sh v0.X}"
LINE="$(grep "^${V}|" versions.txt || true)"
[ -n "$LINE" ] || { echo "unknown version $V (see versions.txt)"; exit 1; }
MSG="$(echo "$LINE" | cut -d'|' -f2)"
PATHS="$(echo "$LINE" | cut -d'|' -f3)"

[ -d .git ] || git init -b main

for p in $PATHS; do
  if [ -e "$p" ]; then git add -- "$p"; else echo "skip (not created yet): $p"; fi
done

if git diff --cached --quiet; then
  echo "nothing staged for $V - did you run that step yet?"; exit 1
fi
git commit -m "$V: $MSG"
git tag -f "$V"
echo
echo "Done. Now push:  git push origin main --tags"

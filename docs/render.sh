#!/usr/bin/env bash
# Re-renders docs/img/*.png from the Three.js scene. Needs Python and Chrome or Edge (set BROWSER to its path).
cd "$(dirname "$0")" || exit 1
BROWSER="${BROWSER:-/c/Program Files/Google/Chrome/Application/chrome.exe}"
python -m http.server 8765 --bind 127.0.0.1 >/dev/null 2>&1 & server=$!
trap 'kill $server' EXIT; sleep 1
tmp=$(mktemp -d); out=$(pwd -W 2>/dev/null || pwd)
ids=${*:-$(grep -oP "id: '\K[a-z]+" projects.js)}
n=0; pids=()
for id in $ids; do
  timeout 40 "$BROWSER" --headless=new --user-data-dir="$(cygpath -w "$tmp/$id" 2>/dev/null || echo "$tmp/$id")" --enable-unsafe-swiftshader --hide-scrollbars \
    --force-device-scale-factor=2 --window-size=1000,500 --timeout=8000 \
    --screenshot="$out/img/$id.png" "http://127.0.0.1:8765/?shot#$id" >/dev/null 2>&1 &
  pids+=($!); n=$((n+1)); [ $((n % 3)) = 0 ] && wait "${pids[@]}" && pids=()
done
[ ${#pids[@]} -gt 0 ] && wait "${pids[@]}"
rm -rf "$tmp"; ls -la img

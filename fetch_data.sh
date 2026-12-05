#!/bin/bash
# Download and unpack the observation into data/obs.MS (uses $GITHUB_TOKEN while the repo is private)
set -euo pipefail
API=https://api.github.com/repos/flomertens/nenufar-cal-handson/releases/tags/data-v1
cd "$(dirname "$0")"
mkdir -p data
[ -d data/obs.MS ] && { echo "data/obs.MS already there"; exit 0; }
auth=()
[ -n "${GITHUB_TOKEN:-}" ] && auth=(-H "Authorization: Bearer $GITHUB_TOKEN")
asset=$(curl -fsSL "${auth[@]}" "$API" | python3 -c 'import json, sys; print(json.load(sys.stdin)["assets"][0]["url"])')
curl -fL "${auth[@]}" -H "Accept: application/octet-stream" "$asset" | tar -xzf - -C data
echo "data/obs.MS ready"

#!/bin/bash
# Download and unpack the observation into data/obs.MS
set -euo pipefail
URL=https://github.com/flomertens/nenufar-cal-handson/releases/download/data-v1/obs.MS.tar.gz
cd "$(dirname "$0")"
mkdir -p data
[ -d data/obs.MS ] && { echo "data/obs.MS already there"; exit 0; }
curl -fL "$URL" | tar -xzf - -C data
echo "data/obs.MS ready"

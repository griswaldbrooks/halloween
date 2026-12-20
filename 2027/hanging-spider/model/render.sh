#!/bin/bash
# Usage: render.sh VIEW [quick]
set -eu
D=$(dirname "$(realpath "$0")")
E="${XDG_CACHE_HOME:-$HOME/.cache}/hanging-spider-blender"
OPENBLAS_NUM_THREADS=1 "$E/bin/python" "$D/studio.py" "$@"

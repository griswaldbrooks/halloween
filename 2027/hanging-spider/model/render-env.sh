#!/bin/bash
# Optional, only for redrawing the figures. Needs uv. Blender's module is a large download.
set -eu
E="${XDG_CACHE_HOME:-$HOME/.cache}/hanging-spider-blender"
uv venv "$E" --allow-existing --python 3.11
uv pip install --python "$E/bin/python" bpy==4.5.6 numpy==1.26.4 scipy==1.17.1

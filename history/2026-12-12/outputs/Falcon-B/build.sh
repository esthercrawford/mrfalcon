#!/bin/sh
set -e
cd "$(dirname "$0")"
mkdir -p STL
uv run --offline --python 3.12 --with cadquery==2.8.0 --with trimesh python -u design.py

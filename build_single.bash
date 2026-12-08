#!/bin/bash
# Build the slides, then inline all assets into a single self-contained HTML file.
set -euo pipefail

./build.bash
uv run scripts/inline_html.py public/index.html dist/talk.html

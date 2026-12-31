#!/bin/bash
# Rebuilds every deliverable. Needs Python 3, Node, Playwright with Chromium.
# First run installs local dependencies into ./_work (git-ignored).
set -e; cd "$(dirname "$0")"; export P="$(cd ../.. && pwd)" S="$PWD/_work" GLEAMUP_FONTS="$PWD/fonts"; export PY="$S/v/bin/python3"
mkdir -p $S/x $S/npm; ln -sfn $PWD/fonts $S/fonts; export NODE_PATH="$(npm root -g)"
[ -x $PY ] || { python3 -m venv $S/v; $S/v/bin/pip -q install fonttools brotli skia-pathops uharfbuzz cairosvg pymupdf pillow numpy; }
[ -d $S/npm/node_modules ] || (cd $S/npm && npm init -y >/dev/null && npm i svgo @resvg/resvg-js)
$PY export.py; node svgo.mjs; node png.mjs $S/x/jobs.json & J=$!
bash build_boards.sh; $PY board_small.py; node resvg.mjs 2560 $S/x/small.svg $P/00_Presentation/Gleamup_Small_Size_Test.png
$PY site.py; wait $J; $PY qa.py
# The exploration studies (01_, 02_) use extra Google Fonts; download those from github.com/google/fonts to re-run them.

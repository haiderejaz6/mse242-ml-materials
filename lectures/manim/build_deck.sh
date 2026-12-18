#!/bin/bash
# usage: build_deck.sh file.py OUTNAME Scene1 Scene2 ...
set -e
mkdir -p logs out
f=$1; out=$2; shift 2
manim-slides render "$f" "$@" > "logs/$out.render.log" 2>&1
manim-slides convert "$@" "out/$out.html" --one-file --offline \
  -ccdn_url=https://raw.githubusercontent.com/hakimel/reveal.js/6.0.1 > "logs/$out.convert.log" 2>&1
echo "built out/$out.html"

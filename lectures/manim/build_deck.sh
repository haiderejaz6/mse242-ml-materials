#!/bin/bash
# Build one lecture's slides into out/.
#   ./build_deck.sh 15            final quality
#   ./build_deck.sh --draft 15    quick look: small, fewer frames
# or name everything yourself:
#   ./build_deck.sh file.py OUTNAME Scene1 Scene2 ...
set -e
cd "$(dirname "$0")"
quality=()
if [ "$1" = "--draft" ]; then
  quality=(-ql)
  export MSE242_DRAFT=1
  shift
fi
if [[ "$1" =~ ^[0-9]+$ ]]; then
  # shellcheck disable=SC2046  # file, deck name and scene names are single words
  set -- $(python slide_source.py "$1")
fi
[ $# -ge 3 ] || { echo "usage: ./build_deck.sh [--draft] LECTURE_NUMBER"; exit 1; }
mkdir -p logs out
f=$1; out=$2; shift 2

run() {  # run a step, keep its output in a log, show the end of the log if it fails
  log=$1; shift
  "$@" > "$log" 2>&1 || { tail -n 25 "$log"; echo "FAILED. Full log: lectures/manim/$log"; exit 1; }
}
echo "rendering $out, this takes a few minutes ..."
run "logs/$out.render.log" manim-slides render ${quality[@]+"${quality[@]}"} "$f" "$@"
run "logs/$out.convert.log" manim-slides convert "$@" "out/$out.html" --one-file --offline \
  -ccdn_url=https://raw.githubusercontent.com/hakimel/reveal.js/6.0.1
grep -h "LAYOUT OVERFLOW" "logs/$out.render.log" || true
echo "built lectures/manim/out/$out.html"

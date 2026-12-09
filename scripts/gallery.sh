#!/usr/bin/env bash
# Render the gallery of the landing pages: terminal captures of FACE's runs, as SVG images.
#
#   docs/public/gallery/<name>.svg and <name>-dark.svg    generated here, never edited by hand
#
# FACE draws no figures: what it makes is coloured text in a terminal, so the gallery shows its runs. This script
# builds the library with fobis (mode face-static-gnu, gfortran, on the CPU) in a temporary directory, compiles three
# programs against it and runs them: the Quick start's message (the snippet of README.md and docs/index.md), and the
# two samples of the documentation's usage example, call colors_samples and call styles_samples. FACE writes its SGR
# sequences whatever the output is, so the captures are the programs' standard output. Each image is a terminal window
# showing one capture, rendered by scripts/ansi2svg.py in the documentation's colours (light and dark). The runs
# print no times nor paths: running the script twice gives the same bytes.
#
# Usage: bash scripts/gallery.sh      (FC=/path/to/gfortran: another gfortran)
set -euo pipefail
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
gallery=$root/docs/public/gallery
fc=${FC:-gfortran}
export CUDA_VISIBLE_DEVICES= # the gallery shows CPU runs
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd "$root" && fobis build --mode face-static-gnu --build-dir "$work/lib" --quiet > "$work/build.log" 2>&1) ||
  { cat "$work/build.log" >&2; exit 1; }

cat > "$work/message.f90" << 'EOF'
program message
use face
implicit none
character(len=:), allocatable :: error_message

error_message = colorize('error:', color_fg='red', style='underline_on')//' file not found!'
print '(A)', error_message
print '(A)', colorize('suggestion: check your configuration', color_fg='blue')
print '(A)', colorize('188', color_fg='#2EF5C0')//colorize(' km/h', color_fg='#FFB000', color_bg='#101010')
print '(A)', colorize('Hello', color_fg='red')//colorize(' World', color_fg='blue', style='underline_on')
endprogram message
EOF
printf 'program colors\nuse face\nimplicit none\ncall colors_samples\nendprogram colors\n' > "$work/colors.f90"
printf 'program styles\nuse face\nimplicit none\ncall styles_samples\nendprogram styles\n' > "$work/styles.f90"

mkdir -p "$gallery"
rm -f -- "$gallery"/*.svg
image() { # image NAME TITLE COLS ROWS (0: as the capture)
  local name=$1 title=$2 cols=$3 rows=$4
  "$fc" -I"$work/lib/mod" "$work/$name.f90" "$work/lib/libface.a" -o "$work/$name"
  { printf '$ ./%s\n' "$name"; (cd "$work" && "./$name"); } > "$work/$name.txt"
  python3 "$root/scripts/ansi2svg.py" --theme light --cols "$cols" --rows "$rows" --title "$title" "$work/$name.txt" \
          "$gallery/$name.svg"
  python3 "$root/scripts/ansi2svg.py" --theme dark --cols "$cols" --rows "$rows" --title "$title" "$work/$name.txt" \
          "$gallery/$name-dark.svg"
}
image message 'colorize: a message' 44 9
image colors  'call colors_samples' 0 0
image styles  'call styles_samples' 0 0
echo "gallery: $(ls "$gallery"/*.svg | wc -l) images in docs/public/gallery"

#!/bin/bash
# sheet.sh Name first last [cols] [dpi] : contact sheet of PDF pages -> sheet_Name_first.png in the current folder
set -e; d=$(mktemp -d); pdftoppm -r "${5:-60}" -png -f "$2" -l "$3" "$1.pdf" "$d/k"
montage "$d"/k-*.png -tile "${4:-6}x" -geometry +4+4 -background '#888' "sheet_$1_$2.png"; rm -r "$d"; echo "sheet_$1_$2.png"

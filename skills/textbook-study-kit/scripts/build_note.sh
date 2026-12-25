#!/bin/bash
# build_note.sh Name : compile a note or the guide (no .tex) in the current folder; report errors, overfull lines, pages
latexmk -pdf -interaction=nonstopmode "$1.tex" >"$1.build.log" 2>&1
grep -E -A4 "^!" "$1.log" | head -20; grep -E "Overfull|undefined|Missing char" "$1.log" | sort | uniq -c | head
pdfinfo "$1.pdf" | grep Pages

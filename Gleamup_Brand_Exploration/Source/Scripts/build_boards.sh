#!/bin/bash
# boards, mockups, guidelines. needs env: P (project), S (work dir), PY, GLEAMUP_FONTS
set -e; X=$S/x
$PY boards.py & $PY mockups.py & wait
a=(); for f in $P/0*/Mockups/*.svg; do a+=(1600 $f ${f%.svg}.png); done
node resvg.mjs 4096 $X/four.svg $P/00_Presentation/Gleamup_Four_Concepts.png & node resvg.mjs 4096 $X/mono.svg $P/00_Presentation/Gleamup_Monochrome_Comparison.png & node resvg.mjs "${a[@]}" & $PY guides.py & wait
[ -n "$NOPDF" ] || node pdf.mjs $X/g_all.html $P/00_Presentation/Gleamup_Brand_Presentation.pdf $X/g_precision.html $P/01_Precision/Guidelines/Gleamup_Precision_Guidelines.pdf $X/g_fresh.html $P/02_Fresh_Club/Guidelines/Gleamup_Fresh_Club_Guidelines.pdf $X/g_authority.html $P/03_Authority/Guidelines/Gleamup_Authority_Guidelines.pdf $X/g_after.html $P/04_After_Hours/Guidelines/Gleamup_After_Hours_Guidelines.pdf

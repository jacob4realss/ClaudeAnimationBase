#!/bin/bash
# builds the brand kit + guidelines PDF. env: P S PY GLEAMUP_FONTS B
set -e; $PY kit.py & A=$!; $PY manual.py; wait $A
node pdf.mjs $S/x/manual.html $S/x/manual.pdf
$PY - <<X
import pymupdf,json; D=pymupdf.open("$S/x/manual.pdf"); D.set_toc(json.load(open("$S/x/toc.json"))); D.set_metadata({'title':'Gleamup brand guidelines','author':'Gleamup'}); D.save("$B/Gleamup_Brand_Guidelines.pdf",garbage=4,deflate=True)
X

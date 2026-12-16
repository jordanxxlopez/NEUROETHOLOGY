#!/bin/bash
# build V4 from c4_tune via content_l3_v4final, render, and report rendered fill
cd "$(dirname "$0")"
python3 - <<'P'
import pprint, c4_tune as c
with open("content_l3_v4final.py","w") as f:
    f.write("# Lecture 3 Version 4 final text: 3 teaching main bullets per slide, each with teaching sub-bullets.\nfrom content_l3_v4 import TITLES, TAKEAWAYS\n\nS = ")
    f.write(pprint.pformat(c.S, width=200)); f.write("\n")
P
BOXW=5532120 HFRAC=1 FIXED_A=14 FIXED_B=${BSIZE:-15.5} SRC=L3S.pptx DATA=l3.json LEC=3 BOLD=${BOLDC} CONTENT=content_l3_v4final SUFFIX=_V4 python3 build_ab.py >/dev/null
rm -rf render4 && mkdir render4 && timeout 500 soffice --headless --convert-to pdf --outdir render4 Neuroethology_Lecture3_Scaffolded_V4_Version_A.pptx Neuroethology_Lecture3_Scaffolded_V4_Version_B.pptx >/dev/null 2>&1
cd render4 && for v in A B; do pdftoppm -r 50 -png Neuroethology_Lecture3_Scaffolded_V4_Version_$v.pdf $v; done; cd ..
python3 - <<'P'
import rfill
A,B=rfill.fill("A"),rfill.fill("B")
low=[n for n in A if min(A[n],B[n])<0.90]; high=[n for n in A if max(A[n],B[n])>0.99]
print("A min %.2f mean %.2f max %.2f | B min %.2f mean %.2f max %.2f"%(min(A.values()),sum(A.values())/len(A),max(A.values()),min(B.values()),sum(B.values())/len(B),max(B.values())))
print("LOW:",[(n,round(A[n],2),round(B[n],2)) for n in low])
print("HIGH:",[(n,round(A[n],2),round(B[n],2)) for n in high])
P

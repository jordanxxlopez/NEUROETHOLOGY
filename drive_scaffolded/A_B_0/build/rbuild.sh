#!/bin/bash
# build L0 V4 from c4_tune via content_l0_v4final, render, and report rendered fill
cd "$(dirname "$0")"
python3 trim.py > trim.log || exit 1
HFRAC=1 FIXED_A=14 FIXED_B=${BSIZE:-15.5} SRC=src/L0A.pptx DATA=l0b.json LEC=0 BOLD=334452 CONTENT=content_l0_v4final SUFFIX=_V4 python3 build_ab.py >/dev/null || exit 1
rm -rf render4 && mkdir render4 && timeout 1200 soffice --headless --convert-to pdf --outdir render4 Neuroethology_Lecture0_Scaffolded_V4_Version_A.pptx Neuroethology_Lecture0_Scaffolded_V4_Version_B.pptx >/dev/null 2>&1
cd render4 && for v in A B; do pdftoppm -r 50 -png Neuroethology_Lecture0_Scaffolded_V4_Version_$v.pdf $v; done; cd ..
python3 - <<'Q'
import rfill
A,B=rfill.fill("A"),rfill.fill("B")
low=[n for n in A if min(A[n],B[n])<0.90]; high=[n for n in A if A[n]>1.0 or B[n]>1.01]
print("A min %.2f mean %.2f max %.2f | B min %.2f mean %.2f max %.2f"%(min(A.values()),sum(A.values())/len(A),max(A.values()),min(B.values()),sum(B.values())/len(B),max(B.values())))
print("LOW:",[(n,round(A[n],2),round(B[n],2)) for n in low])
print("HIGH:",[(n,round(A[n],2),round(B[n],2)) for n in high])
Q

import os, sys, importlib
os.environ.setdefault("BOXW", "5829300"); os.environ.setdefault("CONTENT", "content_l0_v4final")
os.environ.setdefault("SRC","src/L0A.pptx"); os.environ.setdefault("DATA","l0b.json")
import build_ab as b, rfill
c = importlib.import_module(os.environ["CONTENT"])
A, B = rfill.fill("A"), rfill.fill("B")
out = []
for n, g in sorted(c.S.items()):
    ea = b.layout("A", g, 14)[1] / b.H_PT; eb = b.layout("B", g, 15.5)[1] / b.H_PT
    out.append((n, round(ea, 2), round(eb, 2), round(A.get(n, 0), 2), round(B.get(n, 0), 2)))
for o in out: print(*o)

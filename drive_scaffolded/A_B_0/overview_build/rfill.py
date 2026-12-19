# rendered fill per slide (from render4 PNGs): fraction of the text box height used by text
from PIL import Image
import glob, numpy as np, sys
def fill(v):
    out={}
    for f in sorted(glob.glob(f"render4/{v}-*.png")):
        n=int(f.split("-")[-1].split(".")[0])
        if n in (1,35,60): continue
        a=np.asarray(Image.open(f).convert("L")); H,W=a.shape
        top,bot=int(H*1.155/7.5),int(H*6.80/7.5)
        col=a[top:int(H*6.95/7.5), int(W*0.45/13.333):int(W*6.8/13.333)]
        rows=np.where((col<150).sum(1)>0)[0]
        out[n]=(rows.max())/(bot-top) if len(rows) else 0
    return out
if __name__=="__main__":
    A,B=fill("A"),fill("B")
    for n in sorted(A): print(n,"A %.2f B %.2f"%(A[n],B[n]), "LOW" if min(A[n],B[n])<0.9 else "")

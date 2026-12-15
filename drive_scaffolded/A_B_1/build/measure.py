import os, build_ab as b, importlib
c=importlib.import_module(os.environ["CONTENT"])
def w(t): return len(t.replace('**','').replace('*','').split())
lo=[];hi=[]
for n,g in sorted(c.S.items()):
    ra=b.layout("A",g,14)[1]/b.H_PT; rb=b.layout("B",g,15)[1]/b.H_PT
    words=sum(w(m)+sum(w(s) for s in subs) for m,subs in g)
    flag=""
    if ra>1.0 or rb>1.0: flag="OVER"; hi.append(n)
    elif ra<0.9 or rb<0.9: flag="under"; lo.append(n)
    print(n,words,"A %.2f B %.2f %s"%(ra,rb,flag))
print("under:",lo); print("over:",hi)

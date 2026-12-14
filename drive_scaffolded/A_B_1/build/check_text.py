import re,sys
sys.path.insert(0,'/home/user/NEUROETHOLOGY/tools')
import style_rules as sr
import os, importlib
_c=importlib.import_module(os.environ.get('CONTENT','content_l1'))
S,TAKEAWAYS,TITLES=_c.S,_c.TAKEAWAYS,_c.TITLES
# S,TAKEAWAYS,TITLES
BAN=[r"\bnot\b",r"n't\b",r"\bcannot\b",r"\bonly\b",r"\blimit",r"\bunknown\b",r"\bunresolved\b",r"\bremains? (open|unclear)",r"\balone\b",r"\bmerely\b",r"\bproof\b",
 r"\bhowever\b",r"\bcaveat",r"\bestablish",r"\bnecessarily\b",r"\bfail",r"\bwithout establishing",r"\blike\b",r"\bas if\b",r"\bakin\b",r"\bmetaphor",r"\banalog",
 r"\btogether\b",r"\bbring",r"\bread together",r"\bcompar(ison|ed with)\b",r"\bthis (slide|figure|panel)\b",r"\b(I|we|our|us|let's)\b",r"—",r"\bwill\b",r"\bis going to\b",
 r"\b(is|are|was|were) \w+ing\b",r"\bseparates\b",r"\bnext\b",r"\bthe comparison\b",r"\bimportantly\b",r"\bin turn\b",r"\bsuggest",r"\bremains\b",r"\bhypothes",r"\bpreliminary\b"]
words=[]
def strip(t): return t.replace("**","").replace("*","")
for n,g in sorted(S.items()):
    for i,(a,b) in enumerate(g):
        t=strip(a+" "+b); words.append(len(t.split()))
        hits=[p for p in BAN if re.search(p,t,re.I if p not in (r"\b(I|we|our|us|let's)\b",) else 0)]
        fp=sr.framing_problems(t)+[("stats",x) for x in sr.stats_problems(t)]+([("lim",1)] if sr.LIMITATION.search(t) else [])
        if hits or fp: print(n,i+1,hits,fp,"::",t[:160])
print("paras",len(words),"min",min(words),"max",max(words),"mean",sum(words)/len(words))
tot={n:sum(len(strip(a+' '+b).split()) for a,b in g) for n,g in S.items()}
print("slide words min/max",min(tot.values()),max(tot.values()), sorted(tot.items(),key=lambda x:x[1])[:5], sorted(tot.items(),key=lambda x:-x[1])[:5])

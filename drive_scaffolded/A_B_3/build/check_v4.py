import re, sys, itertools
sys.path.insert(0, '/home/user/NEUROETHOLOGY/tools')
import style_rules as sr
from content_l3_v4final import S, TAKEAWAYS
def plain(t): return t.replace("**", "").replace("*", "")
sents = []; issues = 0
for n, g in sorted(S.items()):
    if len(g) != 3: print("STRUCT groups", n); issues += 1
    for i, (m, subs) in enumerate(g):
        ms = [x for x in re.split(r'(?<=[.!?])\s+', plain(m)) if x]
        if len(ms) < 2: print("STRUCT main<2 sentences", n, i + 1); issues += 1
        if not subs: print("STRUCT no sub", n, i + 1); issues += 1
        for t in [m] + list(subs):
            p = plain(t)
            fp = sr.framing_problems(p) + [("stats", x) for x in sr.stats_problems(p)] + ([("limitation",)] if sr.LIMITATION.search(p) else [])
            if "—" in p: fp.append(("emdash",))
            if fp: print("STYLE", n, i + 1, fp, "::", p[:120]); issues += 1
            for s in re.split(r'(?<=[.!?])\s+', p):
                if s: sents.append((n, s))
def toks(s): return set(w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 3)
sim = []
for (n1, a), (n2, b) in itertools.combinations(sents, 2):
    A, B = toks(a), toks(b)
    if len(A) >= 4 and len(B) >= 4:
        j = len(A & B) / len(A | B)
        if j >= 0.5: sim.append((round(j, 2), n1, a, n2, b))
for x in sorted(sim, reverse=True): print("SIMILAR", x)
print("issues", issues, "similar pairs", len(sim), "sentences", len(sents))

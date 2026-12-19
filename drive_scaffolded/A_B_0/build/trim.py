# Drop the last k fill sentences of each slide, with k per slide from drops.json (set by render-based iteration).
import os, json, pprint
import c4_tune as c
drops = {int(k): v for k, v in json.load(open("drops.json")).items()} if os.path.exists("drops.json") else {}
for n in sorted(c.S):
    fills = [t for (m, t) in c.FILL if m == n]
    for t in fills[len(fills) - drops.get(n, 0):] if drops.get(n, 0) else []:
        for i, (m, s) in enumerate(c.S[n]):
            if t in s:
                c.S[n][i] = (m, [x for x in s if x != t]); break
with open("content_l0_v4final.py", "w") as f:
    f.write("# Lecture 0 Version 4 final text (introductory survey).\nfrom content_l0_v4 import TITLES, TAKEAWAYS\n\nS = ")
    f.write(pprint.pformat(c.S, width=200)); f.write("\n")
print("drops", sum(drops.values()))

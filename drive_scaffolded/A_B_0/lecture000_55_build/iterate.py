# One iteration: read rendered fill, add a drop to each overflowing slide, report whether anything changed.
import json, os, rfill
A, B = rfill.fill("A"), rfill.fill("B")
d = {int(k): v for k, v in json.load(open("drops.json")).items()} if os.path.exists("drops.json") else {}
over = [n for n in A if A[n] > 1.0 or B[n] > 1.01]
for n in over: d[n] = d.get(n, 0) + 1
json.dump(d, open("drops.json", "w"))
print("over:", over)

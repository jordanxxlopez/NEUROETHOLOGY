# Lecture 2 Version 4: three teaching main bullets per slide, each with one or more teaching sub-bullets.
import c4_1, c4_2, c4_3, c4_4
from content_l2_v3 import TITLES as _T
S = {}
for m in (c4_1, c4_2, c4_3, c4_4):
    S.update(m.S)
TAKEAWAYS = c4_4.TAKEAWAYS
TITLES = dict(_T)
TITLES.update({
    53: "Each wave of gene expression serves different cell functions",
})

# Lecture 1 Version 4: three teaching main bullets per slide, each with one or more teaching sub-bullets.
import c4_1, c4_2, c4_3, c4_4
from content_l1_v3 import TITLES as _T
S = {}
for m in (c4_1, c4_2, c4_3, c4_4):
    S.update(m.S)
TAKEAWAYS = c4_4.TAKEAWAYS
TITLES = dict(_T)
TITLES.update({
    12: "Digging marks reveal where a wasp expects its nest",
    18: "The final approach to the nest relies on vision",
    19: "Wasps find a sealed nest entrance by sight",
    43: "FoxP2 regulates many genes in song neurons",
    44: "Reduced FoxP2 in part of Area X alters learning",
    45: "Lower FoxP2 changes how Area X neurons work",
    49: "Song deficits after FoxP2 knockdown emerge during learning",
})

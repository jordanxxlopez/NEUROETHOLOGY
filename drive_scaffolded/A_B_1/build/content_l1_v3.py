# Lecture 1 Version 3: content-first, full-length teaching (merges slides 2-30 and 31-59).
import content_l1_v3a as _a
import content_l1_v3b as _b

S = {}
S.update(_a.S)
S.update(_b.S)
TAKEAWAYS = _b.TAKEAWAYS

# Content-first titles replacing method- or limitation-worded ones.
TITLES = {
    21: "Behavior and neurons are different levels of one explanation",
    23: "The voltage clamp reveals the currents behind a spike",
    24: "Holding voltage steady exposes each ion's conductance",
    42: "Lowering FoxP2 tests its role in song learning",
    53: "Pale objects are removed fastest",
    54: "Nest sanitation as the origin of egg removal",
    55: "Egg removal depends on the ability to grasp",
    59: "Duty cycle identifies candidate sonar jammers",
}

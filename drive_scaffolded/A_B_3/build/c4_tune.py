# Lecture 3 V4: fact-check corrections and fill tuning applied on top of the chunk files.
from content_l3_v4 import S, TITLES, TAKEAWAYS

def setgroup(n, i, main=None, subs=None):
    m, s = S[n][i]
    S[n][i] = (main if main is not None else m, subs if subs is not None else s)

def rep(n, old, new):
    hit = False
    for i, (m, s) in enumerate(S[n]):
        if old in m:
            m = m.replace(old, new); hit = True
        s2 = []
        for x in s:
            if old in x:
                x = x.replace(old, new); hit = True
            s2.append(x)
        S[n][i] = (m, s2)
    assert hit, (n, old)

def addsub(n, i, *texts):
    m, s = S[n][i]
    S[n][i] = (m, list(s) + list(texts))

def dropsub(n, i, text):
    m, s = S[n][i]
    assert text in s, (n, text)
    S[n][i] = (m, [x for x in s if x != text])

# ---- FACT-CHECK CORRECTIONS ----
# 9: Booth et al. (2009): first instar has 2 functional hairs per cercus, second instar about 39.
setgroup(9, 2, main="The hair field grows as the animal develops. A **first-instar** nymph has only **two** functional wind-sensitive hairs on each cercus, yet it already performs organized escape.",
         subs=["An **instar** is a developmental stage between two molts.",
               "New hairs are added at each molt, and each hair keeps its own **identified** sensory neuron."])
# 28: removed our own inference about thoracic circuits.
setgroup(28, 2, subs=["Changes produced by added spikes can be measured against this **preserved** relation."])
# 45: controls' most common rear-wind trajectory stated more cautiously.
rep(45, "Rear wind most often drew trajectories near **175°**, almost directly away from the source.", "Rear wind often drew trajectories near **175°**, almost directly away from the source.")
# 46: the adult result came from the same research group.
rep(46, "Booth's group first described this strategy in **adult** cockroaches.", "The same research group first described this strategy in **adult** cockroaches.")
# 50, 51: removed statements the paper does not make.
setgroup(50, 2, subs=["Treated and control nymphs were tested with the **same wind stimuli**."])
dropsub(51, 2, "Treated animals still escaped readily and quickly.")
# 58: wall time differed slightly at 24 h; similar across groups at three weeks.
rep(58, "Time near the arena wall was similar in all groups.", "At three weeks, time near the arena wall was similar in all groups.")

# ---- style and repetition fixes ----
rep(6, "Such **sensitivity** lets the animal detect", "Such **sensitivity** allows the animal to detect")
rep(12, "a **socket** that lets it swing", "a **socket** that allows it to swing")
rep(23, "That shift lets experimenters test **how the pattern is read**.", "That shift allows experimenters to test **how the pattern is read**.")
rep(33, "Summation lets the size of the turn match the wind angle", "Summation allows the size of the turn to match the wind angle")
setgroup(38, 2, subs=["Restoring the spikes reversed much of the change, so the change came from **GI2's missing activity**."])
dropsub(9, 1, "An adult *P. americana* cercus carries about **200 filiform hairs** spread over 18 segments.")
setgroup(9, 2, main="The hair field grows as the animal develops. A newly hatched nymph has only a **handful** of wind-sensitive hairs on each cercus, yet it already performs organized escape.")
setgroup(53, 0, main="En knock-down changed escape choices in the **third instar** as well as the second. The behavioral change therefore **outlasted a molt**.")
rep(23, "Each wind angle produces its own **ratio** of activity across the cells.", "The same puff drives each cell to a **different** level.")
setgroup(27, 2, main="Wind from the right drives the legs into a **leftward** turn, away from the source. The size of the left-turning tendency therefore tracks **where** on the right the wind arrives.")
dropsub(27, 2, "The index allows comparison between **wind alone** and **wind plus added spikes** in the same animal.")
rep(22, "The six cells can be found and named in **every adult** cockroach.", "Each is a **single identified** cell, not a group of similar neurons.")
S[22][1] = (S[22][1][0], ["Right **GI3** prefers wind from the **front right**, around 30° to the right, while right **GI2** prefers the **right rear**."])
rep(18, "In *B. germanica* the response rose **linearly** with wind speed and never plateaued in the range tested.", "In *B. germanica* the response rose **linearly** and never plateaued.")

# ---- FILL: new teaching sentences ----
addsub(3, 1, "Wind from the **side** drew turns of intermediate size.")
addsub(10, 0, "Both coverings used the **same adhesive**, so the material itself was identical in each test.")
addsub(10, 2, "The location of a sensory field on an appendage determines which **air currents** it samples.")
addsub(11, 0, "Rotation turns the hair field so that each hair's plane of movement points in a **new direction** relative to the body.")
addsub(11, 2, "The circuit has no way to detect that its **sensors** have moved.")
addsub(16, 0, "A potential that reaches **threshold** at the start of the axon triggers a spike.",
       "The decay time of each potential sets the **window** within which inputs can add.")
addsub(20, 1, "The thoracic ganglia control the **three pairs of legs**.")
addsub(21, 2, "The path from cercus to thorax spans most of the cockroach's **body length**.")
addsub(24, 0, "Neurons in many sensory systems share this **ambiguity**, because each responds to more than one stimulus property.")
addsub(24, 1, "Reading the **pattern** rather than any single cell keeps the direction estimate stable across gentle and strong puffs.")
addsub(24, 2, "Population codes are widespread, from the wind-sensitive interneurons of **crickets** to the motor cortex of **monkeys**.")
addsub(26, 0, "A tethered animal moves its legs as it would to **rotate its body**, though the body itself stays put.")
addsub(26, 2, "Escape therefore began while the wind was still **building**.")
addsub(34, 0, "The arrow sum points toward the **most likely** source of the wind.")
addsub(34, 2, "Testing a rear-preferring cell can therefore **separate** the two models.")
addsub(40, 0, "A component can be necessary without being sufficient, or sufficient without being necessary.")
addsub(40, 1, "Rotating the cerci tested the role of hair **orientation** without removing anything.")
addsub(43, 0, "Leftover traits of this kind are common in evolution, as in the reduced wings of many **flightless insects**.")
addsub(46, 0, "A single fixed escape direction would allow a predator to **learn** where to strike.")
addsub(46, 2, "A change in perceived direction should alter the **odds** of each trajectory without removing any of them.")
addsub(48, 0, "The changed neuron took on the **branching pattern** of its lateral neighbor in the terminal ganglion.")
addsub(48, 1, "Medial and lateral sensory neurons connect to **different sets** of giant interneurons.")
addsub(49, 0, "RNAi works in many insects, which makes it useful in species without established **genetic tools**.")
addsub(49, 1, "En staining was compared in the same **identified neurons** across animals.")
addsub(52, 1, "A selective error is the signature of a **sensory** change rather than a motor one.")
addsub(54, 2, "Recordings were made at **24 hours** and at one, two and three weeks after injury.")
addsub(55, 1, "The connective reflects the activity of the **giant interneurons**, which receive input from both cerci.")
addsub(59, 0, "A strong response in the left cercus and a weak one in the right signal wind from the **left**.")
addsub(59, 1, "The ratio of right-side to left-side response measures how well the remaining cercus covers the **missing side**.")
rep(55, "The connective reflects the activity of the **giant interneurons**, which receive input from both cerci.", "The connective carries the output of the **giant interneurons** toward the thorax.")
addsub(3, 2, "The run carries the cockroach out of the predator's **striking range**.")
addsub(11, 0, "Rotating the cerci changes the **input** without touching the central circuits or the legs.")
addsub(26, 1, "This speed was essential, because the whole first turn lasts only a few **tens of milliseconds**.")
addsub(26, 0, "The legs pushed against the slick glass much as they would push against the **ground**.")
addsub(48, 2, "Booth and colleagues tested this prediction in **juveniles**, whose small hair sets make identified neurons easy to follow.")
addsub(49, 2, "Behavior could then be compared between animals with and without **En** in these neurons.")
addsub(52, 0, "The error lies in the **report** of wind direction, not in the response to it.")
addsub(55, 2, "A rise in the first week followed by a plateau shows that compensation without treatment is **partial**.")
rep(3, "The run carries the cockroach out of the predator's **striking range**.", "The run carries the cockroach **beyond the reach** of the predator's tongue.")
addsub(3, 0, "High-speed film resolves movements lasting only a few **milliseconds**.")
rep(48, "Booth and colleagues tested this prediction in **juveniles**, whose small hair sets make identified neurons easy to follow.", "Booth and colleagues tested this in **juveniles**, whose identified neurons are easy to follow.")
m, s = S[55][1]
S[55][1] = (m + " The connective carries the output of the **giant interneurons** toward the thorax.", [x for x in s if "connective carries" not in x])
addsub(55, 0, "The left cercus is now the **only** source of wind information for the escape circuit.")
dropsub(48, 1, "Medial and lateral sensory neurons connect to **different sets** of giant interneurons.")
rep(55, "The left cercus is now the **only** source of wind information for the escape circuit.", "The left cercus is now the escape circuit's **only** wind sensor.")

# ---- RETUNE for the narrower box that clears the figures (BOXW=5532120) ----
def dropx(n, text):
    for i, (m, s) in enumerate(S[n]):
        if text in s:
            S[n][i] = (m, [x for x in s if x != text]); return
    raise AssertionError((n, text))
for n, t in [
    (2, "A cercus points backward and outward, so the two cerci sample air arriving from **both sides** and from behind."),
    (2, "This makes it possible to ask how a **specific neuron** contributes to a specific behavior."),
    (3, "High-speed film resolves movements lasting only a few **milliseconds**."),
    (3, "The run carries the cockroach **beyond the reach** of the predator's tongue."),
    (11, "The circuit has no way to detect that its **sensors** have moved."),
    (16, "A potential that reaches **threshold** at the start of the axon triggers a spike."),
    (16, "The decay time of each potential sets the **window** within which inputs can add."),
    (18, "A wide range means the response keeps tracking intensity across many values."),
    (19, "The synapses from one receptor onto different interneurons can differ in **efficacy**, the strength of their effect."),
    (19, "All synapses between cercal afferents and giant interneurons lie in this ganglion."),
    (24, "Neurons in many sensory systems share this **ambiguity**, because each responds to more than one stimulus property."),
    (26, "A tethered animal moves its legs as it would to **rotate its body**, though the body itself stays put."),
    (26, "The legs pushed against the slick glass much as they would push against the **ground**."),
    (26, "Escape therefore began while the wind was still **building**."),
    (34, "The arrow sum points toward the **most likely** source of the wind."),
    (40, "A component can be necessary without being sufficient, or sufficient without being necessary."),
    (49, "RNAi works in many insects, which makes it useful in species without established **genetic tools**."),
    (52, "The error lies in the **report** of wind direction, not in the response to it."),
    (55, "The left cercus is now the escape circuit's **only** wind sensor."),
    (56, "Axon growth and new synapses are more likely in **more active** neurons."),
    (59, "The turn depends on activity across **both sides** of the nerve cord."),
]:
    dropx(n, t)

addsub(5, 0, "*Bufo marinus*, the **cane toad**, eats almost any small animal it can swallow.")
addsub(5, 1, "Sternites form the **underside** of each abdominal segment, close to the cerci.")
addsub(6, 0, "A toad's tongue flips out and back within a few **tens of milliseconds**.")
addsub(6, 1, "A 75 ms head start exceeds the time the cockroach needs to **begin** its turn.")
addsub(6, 2, "Ordinary drafts also move the hairs, so the escape circuit must separate **threats** from background air movement.")
addsub(8, 0, "The hind legs are the **longest** legs of the cockroach.",
       "A leg that retracts pushes its side of the body **forward**, and one that protracts pulls its side **back**.")
addsub(9, 0, "Each receptor neuron has a single **dendrite** at the base of its hair.")
addsub(9, 1, "Adhesive pins the hairs so they cannot **swing**.")
addsub(14, 0, "Each velocity was presented **60 times** in a row, two seconds apart.")
addsub(14, 2, "Faster wind deflects each hair **farther** and for longer.")
addsub(15, 0, "Averaging many responses makes these peaks stand out from **background** firing.")
addsub(15, 1, "Peak size depends on how many afferents fire **together** at that moment.")
addsub(15, 2, "The authors also considered that the two peaks could come from two **different groups** of afferents.")
addsub(17, 0, "*G. portentosa* has **11** cercal segments, *B. craniifer* 15 and *P. americana* 18.")
addsub(22, 0, "Four **dorsal** giant interneurons, GI4 to GI7, form a separate group.")
addsub(22, 2, "Recording one identified cell in many animals gives data that are **comparable** from animal to animal.")
addsub(23, 0, "Each cell's response falls off **gradually** as the wind moves away from its preferred direction.")
addsub(23, 2, "Six cells with **broad, overlapping** tuning cover every direction around the body.")
addsub(25, 0, "The pipette tip is less than a **micrometer** across, fine enough to enter an axon without destroying it.")
addsub(25, 1, "The hooks sat **ahead** of the recording site, closer to the thorax.")
addsub(27, 0, "Twelve milliseconds spans the first **three video frames** of the movement.")
addsub(27, 1, "The index used the joint movements of **all six legs**.")
addsub(27, 2, "Wind from 10° to 150° on the right gave a smooth **family** of index values.")
addsub(28, 0, "Dissection opened the abdomen to expose the **nerve cord** for the electrode.")
addsub(28, 1, "The relation held for wind from the **front** through to the **rear**.")
addsub(29, 0, "Each current pulse drove the axon past **threshold** and evoked one spike.")
addsub(30, 0, "The criterion marks the last moment a spike can still influence the **first movement**.")
addsub(30, 1, "Spike times were measured from a **timing signal** at the start of each trial.")
addsub(31, 0, "Pulse frequency sets **how many** extra spikes the cell fires in the brief window before movement.")
addsub(31, 2, "Abrupt switching suits choices with only **two** sensible options.")
addsub(32, 0, "These left GIs are only **weakly** driven by wind from the right.",
       "Adding spikes to them mimics wind arriving more from the **left**.")
addsub(32, 2, "The motor circuits combine left and right GI activity into a single **net** turning command.")
addsub(35, 0, "GI3 makes a poor test, because both models predict the **same** effect of adding its spikes.")
addsub(35, 1, "Removing a cell is the cleanest test when its contribution has **opposite signs** in two models.")
addsub(36, 0, "Carboxyfluorescein **glows green** under blue light, which also confirms that the cell was filled.")
addsub(37, 0, "Wind from 90° right lies **between** the preferred directions of GI3 and GI2.")
addsub(37, 1, "GI3's front-right arrow **dominated** once GI2's rear arrow was gone.")
addsub(38, 1, "Each animal was tested before ablation, after ablation, and with **replacement** spikes.")
addsub(39, 0, "The surviving anterior axon kept its normal **synapses** in the thorax.")
addsub(39, 1, "Downstream circuits do not register whether spikes began at the **dendrites** or partway along the axon.")
addsub(41, 2, "The units were numbered **1 to 4** from smallest to largest spike amplitude.")
addsub(44, 1, "Turn angle and trajectory differ whenever the animal starts at an **angle** to the wind.")
addsub(45, 0, "**Anterior** wind arrives from in front of the body's midpoint and **posterior** wind from behind it.")
addsub(45, 2, "Evenly spaced trajectories give a predator **no favored** direction to anticipate.")
addsub(47, 0, "The sensory neurons of each cercal segment arise in **medial** and **lateral** groups.")
addsub(47, 1, "En is a nuclear protein, so the stain marks each positive cell's **nucleus**.")
addsub(50, 0, "Tris is a standard **buffer** that keeps a solution's pH stable.")
addsub(50, 1, "Uninjected animals showed the **natural** distribution of escape trajectories.",
       "Pooling the two control groups increased the number of animals for **comparison**.")
addsub(50, 2, "A sham group must match the treated group in **every step** except the active molecule.")
addsub(51, 0, "The **165° to 195°** sector points almost directly away from rear wind.")
addsub(51, 1, "Turning toward a predator is a **dangerous** error for prey.")
addsub(51, 2, "Responses to front wind serve as an **internal control** within the same animals.")
addsub(53, 1, "The wider distribution means treated nymphs scattered their escapes over **more directions**.")
addsub(53, 2, "Early developmental errors can shape behavior long after they **occur**.")
addsub(57, 0, "Exposure ran from 9 to 10 each morning, beginning the **day after** injury.")
addsub(58, 0, "The software **idTracker** followed each animal through the video.")
addsub(58, 1, "Losing a cercus therefore produces a **temporary** rise in activity.")
for n, t in [(6, "A toad's tongue flips out and back within a few **tens of milliseconds**."),
             (15, "Averaging many responses makes these peaks stand out from **background** firing."),
             (25, "The hooks sat **ahead** of the recording site, closer to the thorax."),
             (27, "Wind from 10° to 150° on the right gave a smooth **family** of index values."),
             (47, "En is a nuclear protein, so the stain marks each positive cell's **nucleus**.")]:
    dropx(n, t)
addsub(2, 1, "The cerci are the cockroach's main **wind detectors**.")
addsub(16, 2, "Synchrony also sharpens the **timing** of the interneuron's response.")
addsub(17, 1, "Strong responses from few hairs point to **more output per receptor**.")
addsub(26, 1, "The camera captured every leg in the **same frame**.")
addsub(26, 2, "At every tested angle the puff came from the animal's **right** side.")
addsub(32, 1, "Turning fell with added spikes in **each** of the three left GIs.")
addsub(33, 1, "The output of a summing circuit **tracks** its inputs continuously.")
addsub(37, 2, "The vector account explains why losing an **excitatory** input enlarged the turn.")
addsub(38, 0, "A 300 Hz train delivers one spike every **3.3 ms**.")
addsub(38, 2, "Partial rescue with a slower train shows that GI2's influence scales with its **spike rate**.")
addsub(40, 2, "Adding spikes during a natural stimulus tests sufficiency **within** a working circuit.")
addsub(45, 1, "Untreated nymphs supply the **baseline** for these distributions.")
addsub(49, 0, "The double-stranded RNA spreads through the nymph's **tissues** after injection.")
rep(50, "Treated and control nymphs were tested with the **same wind stimuli**.", "Treated and control nymphs were tested with the **same wind stimuli** from the same tube.")
addsub(51, 2, "Treated nymphs chose among the **same** preferred trajectories as controls.")
rep(53, "Early developmental errors can shape behavior long after they **occur**.", "Early wiring errors shape behavior **long afterward**.")
rep(6, "Ordinary drafts also move the hairs, so the escape circuit must separate **threats** from background air movement.", "Ordinary drafts also move the hairs, so the circuit must tell **threats** from background air.")
rep(17, "In the two larger species, the cerci are about **9%** and **3%** of body length.", "In the larger two species, they are about **9%** and **3%**.")
rep(37, "The vector account explains why losing an **excitatory** input enlarged the turn.", "Losing an **excitatory** input thus enlarged the turn.")
rep(40, "Adding spikes during a natural stimulus tests sufficiency **within** a working circuit.", "Added spikes test sufficiency **within** a working circuit.")
rep(2, "The cerci are the cockroach's main **wind detectors**.", "The cerci are the cockroach's main **wind detectors**, one on each side of the rear of the body.")
rep(50, "a solution of Tris and salt.", "a solution of Tris and salt at pH 7.8.")
rep(50, "The two groups were therefore **pooled** as a single control group.", "The two groups were therefore **pooled** as a single control group for all later comparisons.")
rep(51, "En knock-down changed juvenile escape most strongly when wind came from the **rear**.", "En knock-down changed juvenile escape most strongly when wind came from the **rear**, the direction served by the En-positive medial neurons.")
dropx(51, "Turning toward a predator is a **dangerous** error for prey.")
rep(51, "Treated nymphs chose among the **same** preferred trajectories as controls.", "Treated nymphs used the **same** preferred trajectories as controls.")
rep(6, "A current this slow is far below anything a person could feel on the skin.", "A current this slow is too faint for human **skin** to detect.")
rep(17, "*G. portentosa* **lacks wings** entirely.", "*G. portentosa* **lacks wings** entirely, so its cercal signals serve neither flight nor escape.")
rep(17, "*G. portentosa* **lacks wings** entirely, so its cercal signals serve neither flight nor escape.", "*G. portentosa* **lacks wings** entirely.")
rep(17, "can make up for a smaller hair population.", "can make up for a smaller hair population, as they do in *B. craniifer*.")
rep(51, "not a general loss of wind-evoked movement.", "not a general loss of wind-evoked movement or of the ability to run.")
dropx(17, "Strong responses from few hairs point to **more output per receptor**.")
rep(17, "and *G. portentosa* about **20**.", "and *G. portentosa* about **20**, a **tenfold** range across the three species.")

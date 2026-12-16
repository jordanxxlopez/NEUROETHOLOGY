# Lecture 2 V4: fact-check corrections and fill tuning applied on top of the chunk files.
from content_l2_v4 import S, TITLES, TAKEAWAYS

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

# ---- FACT-CHECK CORRECTIONS ----
# 43: James & Bell report that vasotocin crosses the blood-brain barrier; the causal "so" was ours.
setgroup(43, 2, subs=["Vasotocin also crosses the **blood-brain barrier**.",
                      "Breathing rate gives a **quick, non-invasive** measure of the peptide's action."])
# 45: the stabilization of the stress axis is the authors' proposal.
rep(45, "Long exposure allows the **stress-hormone axis** to settle into a new stable state, and behavior shifts along with it.",
        "In their account, long exposure lets the **stress-hormone axis** settle into a new stable state, and behavior shifts along with it.")
# 48: the paper links anxiety to vigilance and irritability, not to "more vigorous defense".
rep(48, "could express heightened anxiety as **more vigorous defense**.", "could express heightened anxiety as greater **vigilance and irritability**.")
# 52: the paper gives 12 and 13 clusters in the text but the reverse in the Fig. 2 legend.
setgroup(52, 2, subs=["These genes grouped into **12 to 13 clusters** in each region.",
                      "Each cluster followed its own **profile** of rises and falls across the three time points."])
# 56: the vasotocin gene (avp in stickleback) is a challenge-responsive gene in Bukhari; "future work" removed.
rep(56, "**Vasotocin and avp** appear among the genes that respond to territorial challenge in the brain.",
        "The stickleback **vasotocin gene**, labeled avp, is itself among the genes whose expression shifts after a territorial challenge.")
setgroup(56, 2, main="Social behaviors are shaped by **many genes of small effect**, and behavior in natural populations varies widely between individuals. Both features make the effect of any **one gene** hard to detect.")
# 58: removed our own inference about energy budgets; replaced with the paper's pparg time course.
setgroup(58, 2, subs=["Metabolic genes such as pparg are increasingly linked to **aggression**.",
                      "pparg expression went **up, down and up again** across the three time points."])
# 59: replaced a summary-style sub-bullet with the paper's point on spatial learning.
setgroup(59, 2, subs=["Encounters during territory defense are especially likely to shape **spatial learning** of territory boundaries."])

# ---- FILL: new teaching sentences (fixed fonts; no size changes) ----
def addsub(n, i, *texts):
    m, s = S[n][i]
    S[n][i] = (m, list(s) + list(texts))

rep(2, "and bright blue eyes.", "and **bright blue eyes**.")
addsub(2, 1, "Females stay **dull and mottled**, so color alone marks a breeding male.")
addsub(2, 2, "An owner also chases off **predators** and egg-eating fish that enter his ground.")
addsub(3, 0, "A sign stimulus is usually a **small part** of everything the animal could perceive about an object.")
addsub(3, 1, "The male's visual system treats the **red ventral patch** as the decisive feature of a rival.")
addsub(4, 0, "Models let an experimenter vary **one feature at a time**, which a living rival never allows.",
       "The response to each model reveals which features the male's **nervous system** extracts from a complex scene.")
addsub(5, 1, "When both tendencies are strong, a male shows **mixed behavior**, approaching a rival and then turning away.")
addsub(6, 1, "A red model therefore acts as a **substitute owner** for a neighbor deciding whether to cross.")
addsub(6, 2, "The same signal that provokes fights also **prevents** many fights from starting.")
addsub(7, 1, "A **mirror** against the tank wall draws the full threat posture, because the male treats his reflection as a rival.")
addsub(8, 0, "The owner's **red belly** was equally visible in both tubes, so color could not explain the difference.")
addsub(8, 2, "Ritualized displays are common across territorial animals, from **fiddler crabs** waving claws to **songbirds** singing at boundaries.")
rep(9, "The rule came from earlier studies of **fish behavior**, and Tinbergen stressed that it involves different stimuli acting **at the same moment**.",
       "The rule was first described by **Alfred Seitz** in studies of **cichlid fish**, and Tinbergen stressed that it involves different stimuli acting **at the same moment**.")
addsub(9, 0, "Summation means that **no single feature** is required, as long as enough features together reach the threshold.")
addsub(10, 1, "A ready female **follows** the leading male toward the nest.",
        "Leading ends when the female **enters the nest**, where the next step of courtship begins.")
addsub(11, 0, "The swelling gives a gravid female an outline **visibly different** from a male's.")
addsub(11, 2, "Separate features for separate actions let one male **switch quickly** between fighting rivals and courting females in the same territory.")
addsub(12, 2, "Tinbergen called these links **innate releasing mechanisms**.",
        "A mechanism tuned to the wrong sense would start an action at the **wrong time** or toward the wrong object.")
addsub(13, 0, "His first attack and his first courtship were **complete** and correctly aimed.")
addsub(13, 1, "Isolation removes the chance to **copy** other males while leaving physical maturation intact.")
addsub(14, 2, "Egg rolling of this kind appears in many **ground-nesting birds**, including ducks and gulls.",
        "The egg must travel **uphill** over the rim, so the movement has to hold it against the slope.")
addsub(15, 0, "Each stage of the approach is **more complete** than the one before.")
addsub(15, 2, "Completing the consummatory act **removes the stimulus**, an egg outside the nest, that drove the appetitive phase.")
addsub(16, 0, "Vision acts as a **coarse filter** that lets many candidates through.")
addsub(16, 1, "**Touch receptors** packed in the bill give waterfowl fine tactile sensitivity.")
addsub(17, 0, "Nibbling replaced rolling **as soon as** the rim came under the bill.")
addsub(17, 2, "One object can therefore release **two different acts** in a single encounter.")
addsub(18, 2, "Each link can **fail** on its own, which ends the chain at that point.")
addsub(19, 0, "Early acceptance of almost anything rounded reflects the goose's **broad visual standard**.")
addsub(19, 2, "Visual features matter for the **approach**, while mechanical properties matter for completing the roll.")
addsub(20, 0, "Separate directions of movement let the nervous system control the two components **independently**.")
addsub(20, 2, "A moth turning toward a light and a bacterium swimming up a chemical gradient are classic **taxes**.")
addsub(21, 0, "An observer watching only the goose could not tell that the egg was **gone**.")
addsub(21, 2, "Open-loop control suits movements that are **too fast** for feedback to guide.",
        "Ballistic movements such as a **saccade** of the eye run the same way.")
addsub(22, 0, "A cylinder slips sideways more readily than an egg, so it **demanded more steering**.")
addsub(22, 1, "Timing tied to the object shows that corrections **follow sensory input** rather than a fixed rhythm.")
addsub(23, 1, "The roll does not **depend** on the corrections to run in its normal form.",
        "A light cube also needs little **force**, so it moved easily along the ground.")
addsub(23, 2, "Proportional steering wastes no movement on an object that **needs none**.")
addsub(24, 1, "Each correction is a small loop of **sensing and moving**, repeated throughout the roll.")
addsub(25, 1, "The goose held this stance with the object pressed against her **breast**.")
addsub(26, 0, "The **film record** shows the empty roll beginning without any pause after the loss.")
addsub(26, 1, "Settling is the **final link** of the retrieval chain.")
addsub(27, 0, "The **lift** of the very light cube shows force continuing beyond what the object needed.")
addsub(27, 1, "A fixed force pattern keeps the roll **identical** from one retrieval to the next.")
addsub(28, 2, "An egg balanced on the rim shows the lift arriving at the **wrong place** in the egg's path.",
        "The fit between a fixed movement and its usual setting is shaped by **natural selection**.")
addsub(29, 1, "Each misfire is **predictable** from the program's fixed settings.")
addsub(29, 2, "Speed and accuracy are thus obtained **together** rather than traded against each other.")
addsub(30, 2, "Later models replaced action-specific energy with **internal states** that interact with stimuli in neural circuits.")
addsub(31, 0, "The egg remained in **view** and within reach throughout.")
addsub(31, 2, "Placing nest material is a movement the goose performs often while **sitting** on the nest.")
addsub(32, 2, "Below threshold, an action can **fail** even when its stimulus is perfectly normal.")
addsub(33, 0, "**Before** the break she had rolled these same substitutes.")
addsub(33, 2, "A narrower standard means fewer **mistaken retrievals** late in incubation.")
addsub(34, 0, "Hatching eggs present **open shell margins** as the chick breaks through.")
addsub(34, 2, "A response that is useful most of the time can be **dangerous** at one stage, so its release must change with that stage.")
addsub(36, 1, "In fish the forebrain develops by **folding outward**, so its regions sit in different positions from those of mammals.")
addsub(37, 1, "Vasotocin neurons send **fibers** to other brain regions, where the peptide acts as a neuromodulator.")
addsub(37, 2, "The two regions together hold several **nodes** of that network.")
addsub(38, 1, "Extra **oxygen** after surgery did not improve survival or recovery.")
addsub(39, 1, "**HSV-1** naturally infects neurons, which suits it to delivering genes to the brain.")
addsub(40, 0, "The reporters tested included **EGFP, EYFP, mCherry** and the calcium sensor **GCaMP6f**.")
addsub(40, 1, "Strong expression over several weeks spans the whole period of **behavioral testing**.")
addsub(40, 2, "Each gene was packaged with **GFP**, so treated cells glowed.")
addsub(41, 1, "Development can also **compensate** for a gene present from the start, masking its effect.")
addsub(42, 0, "Vasopressin-family peptides are **highly conserved** across vertebrates.")
addsub(43, 0, "Breathing rate is a sensitive sign of a fish's **physiological arousal**.")
rep(43, "Vasotocin injected into the **body cavity** also raised breathing rapidly.", "Vasotocin injected into the **body cavity** raised breathing within **10 minutes**.")
addsub(43, 1, "Fish received **0.5, 5 or 10 μg** of vasotocin per gram of body weight.",
        "The highest dose raised breathing **later**, by 30 minutes, than the lower doses.")
rep(44, "Each male faced a **slightly smaller male** held in a glass flask inside his territory.",
        "Each male faced a male **5 to 10% smaller** than himself, held in a glass flask inside his territory.")
addsub(44, 1, "Doubling the charge rate turns a moderately aggressive male into a **highly aggressive** one.")
addsub(44, 2, "The residents met a shared pool of **nine** intruder males.")
S[46][0] = (S[46][0][0], [S[46][0][1][0]])
addsub(47, 0, "**Biting** did not change, so MAOA acted on the start of attacks.")
addsub(47, 1, "The drop was small but **consistent** across nearly every treated male.")
addsub(47, 2, "Breathing and charging can be **dissociated** by choosing which signaling system to change.")
addsub(48, 1, "Monoamines act on **brainstem** regions that set the rhythm of breathing.")
addsub(48, 2, "The authors **expected** extra MAOA to raise aggression through faster serotonin turnover.")
addsub(49, 0, "Stable individual differences in aggression are common across **animals**, and some sticklebacks are consistently **bolder** than others.")
addsub(49, 2, "Bites and the **time to first bite** were also repeatable measures of aggression.")
addsub(50, 0, "Fish usually began **breathing** within 30 seconds of returning to their tanks.")
addsub(50, 2, "Fish injected with the virus recovered as quickly as **saline** controls.")
addsub(51, 1, "Each **time point** used its own set of males, since brain tissue can be sampled only once.")
addsub(51, 2, "The flask let the resident **see** the intruder while keeping the two fish apart.")
addsub(52, 0, "The **peak** at 60 minutes came long after the intruder had been removed.")
addsub(52, 2, "Cluster **D1**, for example, fell at 30 minutes, rose at 60 and fell again at 120.")
addsub(53, 2, "Cluster **D1**, which holds the prolactin gene, rose at 60 minutes.")
addsub(54, 0, "Most responding genes **differed** between the two regions.")
addsub(54, 1, "**Opsins** are the light-sensitive proteins of photoreceptors.")
addsub(55, 0, "The network's top **hubs** each regulate more than 30 target genes.")
addsub(55, 1, "Grouping **hormones with transcription factors** suggests that both are switched as one program.")
addsub(55, 2, "**NFATC3** fell at 30 and 60 minutes and became more accessible at 120.")
addsub(56, 1, "Both genes acted in the **diencephalon**, the region that holds the hypothalamus.")
addsub(57, 1, "Changed peaks at 30 minutes were **far fewer** than at 120 minutes.")
addsub(57, 2, "Peaks that open from a closed state may mark **pioneer factors**, proteins that open chromatin for others.")
addsub(58, 1, "**Enhancers** can lie far from the genes they control and loop around to contact them.")
# ---- fill trims (A over the box) and top-ups ----
rep(4, "The response to each model reveals which features the male's **nervous system** extracts from a complex scene.", "Each model's effect reveals which features the male's **nervous system** extracts.")
rep(9, "Summation means that **no single feature** is required, as long as enough features together reach the threshold.", "Summation means that **no single feature** is required if enough features together reach threshold.")
rep(11, "let one male **switch quickly** between fighting rivals and courting females in the same territory.", "let one male **switch quickly** between fighting rivals and courting females.")
rep(19, "Visual features matter for the **approach**, while mechanical properties matter for completing the roll.", "Visual features matter for the **approach**, and mechanical properties for completing the roll.")
rep(22, "Timing tied to the object shows that corrections **follow sensory input** rather than a fixed rhythm.", "Timing tied to the object shows that corrections **follow sensory input**, not a fixed rhythm.")
rep(28, "The fit between a fixed movement and its usual setting is shaped by **natural selection**.", "The fit between a fixed movement and its usual setting reflects **natural selection**.")
rep(40, "Strong expression over several weeks spans the whole period of **behavioral testing**.", "Strong expression over weeks spans all **behavioral testing**.")
rep(51, "Each **time point** used its own set of males, since brain tissue can be sampled only once.", "Each **time point** used separate males, since brain tissue can be sampled only once.")
addsub(16, 2, "Hard **wooden** objects pass the touch test, which is why wooden cubes were rolled.")
addsub(21, 1, "The head's straight path reveals the roll's **own trajectory** with no steering added.")
addsub(23, 0, "A cube resting on one face cannot **roll** like an egg.")
addsub(25, 2, "No reshaping of the curve appeared **during** these failed retrievals.")
addsub(43, 2, "The effect on breathing **outlasted** the peptide's own brief presence in the brain.")
addsub(46, 0, "MAO sits on the outer membrane of **mitochondria**.")
addsub(52, 1, "Each region showed its own **numbers** of up- and down-regulated genes at each time point.")
addsub(54, 2, "At 120 minutes the two regions' overall responses **diverged** more than in the first hour.")
rep(4, "Each model's effect reveals which features the male's **nervous system** extracts.", "Each model reveals which features the male's **nervous system** extracts.")
rep(4, "Models let an experimenter vary **one feature at a time**, which a living rival never allows.", "Models vary **one feature at a time**, which a living rival never allows.")
rep(9, "and Tinbergen stressed that it involves different stimuli acting **at the same moment**.", "and Tinbergen stressed that different stimuli act **at the same moment**.")
rep(11, "The courting male responds to the **shape itself** rather than to the sex of the fish.", "The courting male responds to the **shape itself**, not to the fish's sex.")
rep(19, "Retrieval relies instead on a **rounded, smooth outline** and a **hard surface**.", "Retrieval relies instead on a **rounded outline** and a **hard surface**.")
rep(21, "Open-loop control suits movements that are **too fast** for feedback to guide.", "Open-loop control suits movements **too fast** for feedback.")
rep(22, "Each correction is triggered by the object **pressing against one side** of the bill.", "Each correction is triggered by the object **pressing on one side** of the bill.")
rep(28, "The fit between a fixed movement and its usual setting reflects **natural selection**.", "This fit between movement and setting reflects **natural selection**.")
rep(43, "Vasotocin injected into the **body cavity** raised breathing within **10 minutes**.", "Injection into the **body cavity** raised breathing within **10 minutes**.")
rep(51, "**RNA sequencing** measured the amount of every RNA transcript in each region.", "**RNA sequencing** measured every RNA transcript in each region.")
addsub(46, 1, "After release, monoamines are taken back into cells and then **broken down** by MAO.")
rep(22, "**Feedback control** handles irregular movements that no stored program could predict in advance.", "**Feedback control** handles irregular movements no stored program could predict.")
rep(46, "Despite that difference, the fish enzyme is **functionally comparable**, and trout MAO breaks down serotonin about as effectively as the human enzyme.", "The fish enzyme is still **functionally comparable**, and trout MAO breaks down serotonin as effectively as human MAO.")
rep(43, "The increase lasted **more than two hours**.", "The increase lasted **more than two hours** after a single injection, much longer than the peptide itself survives.")
rep(43, "after a single injection, much longer than the peptide itself survives.", "after a single injection.")
rep(22, "Each correction is triggered by the object **pressing on one side** of the bill.", "Each correction is triggered by **pressure on one side** of the bill.")
rep(46, "A **neurotransmitter** is a chemical signal passed from one neuron to another.", "A **neurotransmitter** is a chemical signal passed between neurons.")
# ---- style and repetition fixes ----
rep(3, "Reacting to one reliable feature lets a male respond **quickly**", "Reacting to one reliable feature allows a male to respond **quickly**")
rep(6, "Advertising a claim by color lets territorial disputes be settled **before any contact** takes place.", "Advertising a claim by color allows territorial disputes to be settled **before any contact** takes place.")
rep(16, "that lets many candidates through.", "that passes many candidates through.")
rep(18, "Chaining lets **one approach** serve several outcomes.", "Chaining allows **one approach** to serve several outcomes.")
rep(45, "long exposure lets the **stress-hormone axis** settle into a new stable state", "long exposure allows the **stress-hormone axis** to settle into a new stable state")
rep(9, "to a male that shows both the **red belly**", "to a male displaying both the **red belly**")
setgroup(56, 0, main="Earlier studies identified **hundreds of genes** that change expression in the stickleback brain after a social interaction. Expression data reveal which genes **respond** to an encounter, and changing a gene reveals whether it **drives** behavior.")
rep(45, "In every vasotocin manipulation, **charging** was the behavior that changed.", "Behavior after a body-cavity injection was tested **30 minutes** later.")
rep(46, "James and Bell delivered a **mouse MAOA** gene to the stickleback diencephalon.", "The gene delivered to the stickleback diencephalon was **mouse MAOA**.")
rep(42, "Native vasotocin comes mainly from the **preoptic area** and **ventral hypothalamus**.", "Broad expression across the diencephalon reached regions **beyond** the native vasotocin cell groups.")
rep(47, "Males given **AVP** or the **fluorescent protein** showed no such drop.", "Neither **AVP** males nor **fluorescent-protein** controls breathed more slowly.")
rep(45, "Behavior after a brain injection was tested **two hours** later.", "Behavior was tested **two hours** after a brain injection and **30 minutes** after a body-cavity injection.")
S[45][2] = (S[45][2][0], [x for x in S[45][2][1] if "30 minutes** later" not in x])
S[45][1] = (S[45][1][0], [x for x in S[45][1][1] if "30 minutes** later" not in x])
addsub(45, 0, "The AVP gene changed charging by a **larger** amount than the injected peptide did.")
rep(45, "A **V1 receptor blocker**, the Manning compound, was also tested by injection into the body cavity.", "A **V1 receptor blocker**, the Manning compound, also acted mainly on **charging**.")

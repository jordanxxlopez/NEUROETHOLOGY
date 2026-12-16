# Fill tuning for Lecture 1 V4: added teaching sub-bullets (new material) and trims.
import copy, content_l1_v4 as base
TITLES = base.TITLES
TAKEAWAYS = base.TAKEAWAYS
S = copy.deepcopy(base.S)

ADD = [
(6,1,"A single bat can catch large numbers of insects in one night, so moths face this danger constantly."),
(7,1,"Placing a trait on such a tree reveals which groups have it and how often it appears or disappears."),
(12,2,"The narrow spread shows a detailed memory, not a rough sense of direction."),
(13,3,"The wider scene serves as a check on the nearby cues."),
(15,3,"A wasp therefore stores its landmarks together with the scene behind them."),
(18,1,"Each possibility predicts a different place for the wasp to search when part of the information is removed."),
(18,3,"Their many small lenses give a coarse image but excellent detection of position and movement across the whole view."),
(19,1,"Pressing the walls into the sand left no gap through which odor could leak."),
(19,3,"Sight alone guides the wasp to an entrance hidden under both sand and plastic."),
(20,2,"Necessity and sufficiency together identify which sense controls this final step of homing."),
(21,1,"Explanations at different levels complement one another, because each answers a different part of the same question."),
(25,2,"When the membrane repolarizes, potassium channels close and the extra outward current fades away."),
(27,2,"Because large depolarizations open more channels faster, potassium current grows quickly near the peak of a spike."),
(28,2,"Because m rises quickly and h falls slowly, their product peaks briefly before inactivation takes over."),
(31,2,"The speed depends on both the membrane's channels and the axon's internal resistance."),
(32,2,"Extra potassium current briefly drives the membrane below rest, a dip called the **afterhyperpolarization**."),
(32,3,"A neuron firing at its maximum rate sends impulses separated by little more than the refractory period."),
(33,1,"The leading edge of the impulse is where sodium channels are newly opening."),
(34,1,"Most birds, such as chickens and pigeons, develop normal calls without ever hearing adults of their species."),
(35,1,"Fast features reflect fine vocal control, and rhythm reflects whole-song timing."),
(35,2,"These differences make isolate song sound slurred and uneven to a listener."),
(37,1,"In wild-type song, no single syllable usually takes up most of the motif."),
(37,2,"This balancing appeared even though each pupil heard only its unbalanced tutor."),
(38,1,"Error alone would push song further from the species norm with every generation."),
(38,3,"The pull toward typical values comes from the learner, so even a poor tutor produces a better pupil."),
(39,2,"Rhythm and spectral features recovered at different speeds."),
(39,3,"Learned song can therefore change much faster than genes, which take many generations to shift."),
(40,1,"Female zebra finches do not sing, so only the males provided song models."),
(40,2,"By the later clutches, colony song came close to the song of normal colonies in most measured features."),
(41,2,"The full species-typical song requires both the inherited biases and generations of learning."),
(42,2,"Each young bird lived with a single adult tutor from which to learn."),
(42,3,"In adult males, FoxP2 levels in Area X also fall while a bird sings alone, linking the gene to singing itself."),
(43,3,"In humans, **FOXP2** was the first gene linked to an inherited speech and language disorder."),
(44,3,"**LMAN** adds variability to practice songs, helping young birds try out different versions."),
(45,1,"The treated volume was similar in knockdown and control birds."),
(46,2,"A song with missing syllables is shorter and less complete than the tutor's motif."),
(46,3,"Female zebra finches prefer well-learned songs, so complete copying matters for a male's **mating success**."),
(47,2,"Knockdown syllables often differed in length from the tutor's versions."),
(47,3,"Entropy is one of several acoustic features used to compare a pupil's syllable with its tutor's."),
(48,1,"Stereotyped song allows a female to recognize a particular male reliably."),
(48,2,"Variable syllable durations also make the timing of the whole song less regular."),
(48,3,"Young birds produce variable song while practicing, and this variability normally shrinks as learning ends."),
(49,1,"Day 90 marks the end of the main learning period in zebra finches."),
(49,2,"Knockdown birds lost ground during the late phase of practice, when normal birds refine their copies."),
(49,3,"Variability that rises with age means the song moved away from a stable form as the birds matured."),
(50,1,"During subsong, a young bird's output barely resembles adult song."),
(51,1,"Tree sparrows are common across Europe and Asia and often breed close to people."),
(52,1,"The three sizes covered objects smaller than, equal to and larger than a sparrow's own egg."),
(52,3,"Latency curves showed how many objects were still in the nest at each point during the hour."),
(53,1,"Tree sparrow eggs are pale and heavily speckled with brown."),
(53,3,"Pale material stands out in a dark nest cavity, where tree sparrows usually breed."),
(54,1,"The **common cuckoo** is the best-known brood parasite in Europe, and its eggs often resemble those of its host."),
(54,3,"Egg rejection in heavily parasitized species may have grown from the same cleaning tendency."),
(55,1,"Many small birds **puncture** a foreign egg with the bill instead of lifting it."),
(55,1,"Lifting a whole egg, called **grasp ejection**, requires a bill wide enough to hold it."),
(56,1,"Sound-producing structures differ between families, so each must be identified separately."),
(56,3,"In tiger moths, the tymbals sit on the thorax and produce rapid trains of clicks."),
(57,1,"Bright warning colors work by day, while warning sounds work against predators that hunt in the dark."),
(57,2,"The sound clusters crossed family lines, grouping moths that are only distantly related."),
(58,1,"Batesian mimicry is named for **Henry Walter Bates**, who studied butterflies in the Amazon."),
(36,2,"Shortening the long syllables moved them back into the normal range."),
(47,1,"Scores near 100 would mean a near-perfect copy of the tutor's syllable."),
(51,3,"Clearing debris also removes material that can harbor nest parasites."),
(55,1,"Each cause offers a different reason why a parasite egg can survive in a nest."),
(59,1,"Duty cycle depends on both how often a moth clicks and how long each click lasts."),
]
for n,g,s in ADD:
    S[n][g-1][1].append(s)

def drop(n,g,startswith):
    subs=S[n][g-1][1]
    for i,s in enumerate(subs):
        if s.startswith(startswith): del subs[i]; return
    raise SystemExit(f"drop miss {n},{g},{startswith}")

# trims for slides that run over
sub=S[2][2][1][0]; S[2][2][1][0]=sub.split(" Neural studies")[0]
drop(3,2,"An animal's development")
drop(5,1,"After that period")
drop(22,1,"Its great width")
drop(23,2,"Because the two currents")
s=S[36][2][1][0]; S[36][2][1][0]=s.replace(", so a bird copying a poor model still moves toward the song typical of its species","")

# --- line-wrap fine tuning (wording tightened, no content lost) ---
def rep(n,g,which,old,new):
    if which=="main":
        m,subs=S[n][g-1]; assert old in m,(n,old); S[n][g-1]=(m.replace(old,new),subs)
    else:
        subs=S[n][g-1][1]
        for i,s in enumerate(subs):
            if old in s: subs[i]=s.replace(old,new); return
        raise SystemExit(f"rep miss {n} {old}")
rep(13,2,"sub","Distant features such as **bushes and the skyline** had not moved","Distant **bushes and the skyline** had not moved")
drop(32,1,"Early second stimuli")
rep(32,1,"sub","Later stimuli produced **progressively larger** responses, and the calculations matched the recorded recovery.","Responses grew **progressively larger** as the delay lengthened, and the calculations matched the recorded recovery.")
rep(35,2,"sub","These differences make isolate song sound slurred and uneven to a listener.","Isolate song therefore sounds slurred and uneven.")
rep(35,3,"sub","They allow isolate and wild-type songs to be compared **feature by feature**.","They allow songs to be compared **feature by feature**.")
rep(36,1,"main","adult tutors that had been raised in isolation and sang **abnormal songs**","adult tutors raised in isolation that sang **abnormal songs**")
rep(47,1,"sub","Scores near 100 would mean a near-perfect copy of the tutor's syllable.","A score of 100 would mean a perfect copy.")
rep(47,2,"sub","Knockdown syllables often differed in length from the tutor's versions.","Knockdown syllables often differed in length from the tutor's.")
rep(51,1,"sub","Tree sparrows are common across Europe and Asia and often breed close to people.","Tree sparrows are common across Europe and Asia.")
rep(51,2,"main","during **egg laying** and during **incubation**","during **egg laying** and **incubation**")
rep(51,2,"main","a standard egg shape about **19.4 mm** long, the size of a sparrow egg","a standard **19.4 mm** egg shape, the size of a sparrow egg")
rep(55,1,"sub","Many small birds **puncture** a foreign egg with the bill instead of lifting it.","Many small birds **puncture** a foreign egg instead of lifting it.")
rep(55,1,"sub","Lifting a whole egg, called **grasp ejection**, requires a bill wide enough to hold it.","Lifting the whole egg, called **grasp ejection**, needs a wide bill.")

# --- repetition and framing fixes ---
rep(20,2,"sub","an entrance that shows no visible opening","an entrance with no visible opening")
m,subs=S[46][1]
S[46][1]=("The syllables that knockdown birds did sing were still recognizable copies of **tutor syllables**. What they lacked was the full set, because parts of the tutor's motif never appeared in their songs.", subs)
m,subs=S[6][0]
S[6][0]=("**Survival value** is judged by a behavior's consequences: whether animals that perform it leave more surviving offspring. For a moth flying at night, the greatest danger is an **insect-eating bat**.", subs)
m,subs=S[46][1]
S[46][1]=(m, ["A zebra finch motif contains several distinct syllables, so losing even one removes a noticeable part of the song.",
              "The pupils heard these syllables many times, because each one lived with its tutor throughout the learning period."])

# --- rendered-fill tuning ---
def addsub(n,g,s): S[n][g-1][1].append(s)
def split(n,g,startswith):
    subs=S[n][g-1][1]
    for i,s in enumerate(subs):
        if s.startswith(startswith):
            import re as _re
            parts=_re.split(r'(?<=[.!?])\s+(?=[A-Z*])',s)
            assert len(parts)>=2,(n,s[:30])
            subs[i:i+1]=[parts[0]," ".join(parts[1:])]; return
    raise SystemExit(f"split miss {n} {startswith}")
addsub(11,1,"Lorenz shared the **1973 Nobel Prize** with Tinbergen and Karl von Frisch.")
addsub(16,3,"The same memory can guide behavior in one setting and stay silent in another.")
addsub(17,2,"Every barrier-tested wasp had followed the cubes in the trial just before.")
addsub(24,2,"The amplifier responds within microseconds, faster than the channels themselves change.")
addsub(37,1,"A song dominated by one syllable sounds monotonous and repetitive.")
addsub(49,1,"At day 65, song is still **plastic**, changing from one day to the next.")
addsub(51,1,"Readiness to clean the nest is one of many behaviors that shift with breeding hormones.")
addsub(53,1,"Colors ranged from white through the natural egg color to dark.")
addsub(58,2,"Müllerian mimicry is named for **Fritz Müller**, who studied butterflies in Brazil.")
addsub(59,2,"In the final attack, a bat emits up to about **200 calls per second**, a burst called the **feeding buzz**.")
addsub(59,3,"Moths with ears can also escape by **diving or flying erratically** away from an approaching bat.")
addsub(42,1,"RNA interference also occurs naturally in cells as a defense against viruses.")
split(14,2,"Shifting the corks")
split(15,3,"Nearby and distant")
split(36,1,"Each tutor and pupil")
split(36,3,"As a result")
rep(2,1,"sub","She returns many times a day carrying prey and must land on the **exact spot** above the hidden tunnel.","She returns many times a day with prey and must land on the **exact spot** above the tunnel.")
rep(10,3,"sub","and moth sounds carry the same principle from **vision to hearing**","and moth sounds carry the principle from **vision to hearing**")
rep(10,1,"sub","so unrelated species shared similar warning sounds","so unrelated species shared warning sounds")
rep(12,2,"sub","The narrow spread shows a detailed memory, not a rough sense of direction.","The narrow spread reflects a detailed memory.")
rep(13,1,"sub","After the wasps had learned the corks, the whole arrangement","Once learned, the whole arrangement")
rep(14,3,"sub","Wasps searching in front of their burrows tend to **stop slightly short**","Searching wasps tend to **stop slightly short**")
rep(32,3,"sub","A neuron firing at its maximum rate sends impulses separated by little more than the refractory period.","At its maximum rate, a neuron fires with gaps barely longer than the refractory period.")
split(13,2,"During this **search flight**")
rep(13,3,"sub","so a moved stone or twig near the nest","so a moved twig near the nest")
rep(11,1,"sub","with Tinbergen and Karl von Frisch.","with Tinbergen and von Frisch.")
rep(11,3,"sub","learns the scene around each new burrow it digs","learns the scene around each new burrow")
rep(12,3,"sub","Because digging is aimed at the nest itself","Because digging targets the nest itself")
rep(12,1,"main","Together, the marks form a physical record of exactly where","Together, the marks record exactly where")
rep(24,2,"sub","The amplifier responds within microseconds, faster than the channels themselves change.","The amplifier responds within microseconds, faster than channels change.")
rep(42,1,"sub","RNA interference also occurs naturally in cells as a defense against viruses.","RNA interference also occurs naturally as a defense against viruses.")
drop(59,3,"Moths with ears can also escape")

# --- replace restating sentences with new material ---
def resub(n,g,startswith,new):
    subs=S[n][g-1][1]
    for i,s in enumerate(subs):
        if s.startswith(startswith): subs[i]=new; return
    raise SystemExit(f"resub miss {n} {startswith}")
resub(13,3,"The wider scene serves","A whole panorama is rarely disturbed at once, so scene matching is hard to fool for long.")
resub(12,2,"The narrow spread","Errors of a few centimeters are tiny compared with the distances the wasp flies on each trip.")
resub(15,3,"A wasp therefore stores","Learning flights capture each landmark against its background from many angles.")
resub(16,3,"The same memory can guide","Honeybees likewise recall different routes depending on the scene they see.")
resub(27,2,"Because large depolarizations","During a spike, this voltage dependence builds potassium current just as the voltage peaks.")
resub(37,2,"The result was a song","**Balanced** syllable use is one of the features that set normal song apart from isolate song.")
resub(41,2,"The full species-typical song","Human language shows a similar interplay, since each child learns it from speakers who learned it themselves.")
resub(41,3,"**Genes and culture** both shape","Part of every zebra finch's song is therefore inherited from earlier tutors rather than from its parents.")
resub(47,2,"Knockdown syllables often differed","Small errors in duration change the **rhythm** of the whole motif.")
resub(49,3,"Variability that rises with age","In normal birds, falling variability marks the **end of active learning**.")
resub(56,2,"This identified the **tegula scales**","Because the clicks come from wing movement, the moth produces them **while flying**.")
drop(55,3,"Females therefore carried out")
drop(57,2,"Defended and undefended moths therefore")
m,subs=S[57][1]
S[57][1]=("Barber and colleagues measured the anti-bat sounds of **33 Ecuadorian moth species**. Each acoustic cluster contained at least one genus that bats found **unpalatable**.", subs)
addsub(55,2,"Hosts unable to remove a parasite egg sometimes desert the nest or build a new floor over the clutch instead.")
addsub(57,2,"The clusters grouped moths by acoustic features such as click rate and frequency rather than by family.")
addsub(57,3,"In experiments, bats learned to avoid a distasteful moth's clicks within a few nights.")
resub(57,2,"The clusters grouped moths by acoustic","The clusters grouped moths by click rate and frequency rather than by family.")
resub(13,3,"A whole panorama is rarely","A whole panorama is rarely disturbed at once.")
resub(42,1,"RNA interference also occurs","RNA interference also protects cells against viruses.")
resub(57,3,"In experiments, bats learned","Bats learned to avoid a distasteful moth's clicks within a few nights.")
resub(57,2,"The clusters grouped moths","The clusters grouped moths by click rate and frequency, not by family.")
rep(42,2,"sub","throughout the period when the bird **memorized and practiced**","while the bird **memorized and practiced**")
rep(42,3,"sub","Because FoxP2 controls many other genes","Because FoxP2 controls many genes")
split(13,3,"When the two sources disagree")

# =================== FACT-CHECK CORRECTIONS (checked against full texts via PubMed Central) ===================
def setgroup(n,g,main=None,subs=None):
    m,s=S[n][g-1]; S[n][g-1]=(main if main is not None else m, subs if subs is not None else s)
# Cormons & Zeil 2023 (doi:10.1371/journal.pone.0282144)
setgroup(2,1,subs=["A female digs a burrow in open sand, lays a single egg in the cell at its end, and kicks sand over the entrance until it is **invisible**.",
                   "She then leaves to collect provisions for her larva and must land on the **exact spot** above the tunnel each time she returns."])
setgroup(2,2,main="Cormons and Zeil found that the wasp locates its hidden entrance **by sight**. They covered nests with layers of **plexiglass, paper and cloth**, and finally with a clear tray **5.9 × 5.9 cm** sealed into the sand, and returning wasps still dug directly above the entrance.",
         subs=["The covers blocked **smell, touch and sound** from the burrow, along with the shape of the sand surface.",
               "The wider visual scene stayed in view, and it was enough to guide the wasp's **final landing**."])
resub(4,2,"Within a minute or two","After these misplaced digs, the wasps **corrected** their search and entered the true burrow.")
setgroup(12,2,subs=["Median errors were **less than 1 cm** in each direction."])
setgroup(13,1,main="A **landmark** is any object near a goal whose position tells an animal where that goal lies. Cormons and Zeil placed **cork stoppers** 3.5 cm tall around the nests of *Microbembex monodonta*, and each wasp learned the arrangement after a **single return** to its nest.",
         subs=["The whole arrangement was then **moved a few centimeters** while the burrow stayed put."])
setgroup(13,2,main="Returning wasps first flew around the shifted corks for **two to three minutes**, and their first dig always landed where the corks now placed the nest. They then hovered over that spot, flew straight to the real entrance, landed and dug.")
resub(17,2,"Every barrier-tested wasp","Eight of these ten wasps had followed the shifted cubes in the trial just before.")
setgroup(18,1,main="A wasp could in principle find its nest by **smell, touch, sound or sight**. Earlier researchers proposed that digger wasps feel the **looser sand** over a burrow, and desert ants follow a plume of **carbon dioxide** rising from their nest.")
setgroup(18,2,main="Cormons and Zeil covered nests with combinations of **plexiglass, paper, cloth and frames**. Different combinations hid **sand relief**, the small variations in surface shape around a nest, along with odors, sound and vibration.")
resub(19,1,"Pressing the walls into the sand","Water poured along the sides soaked into the sand and tightened the seal.")
# Barber et al. 2022 (doi:10.1073/pnas.2117485119)
resub(8,3,"Bats often strike prey first","Bats often strike prey first with a **wing or tail membrane** and pass it to the mouth before biting, so a click at first contact may still give the bat time to drop the moth.")
addsub(8,3,"In one study, bats dropped **75%** of the clicking tiger moths they caught, unharmed.")
# Fehér et al. 2009 (doi:10.1038/nature07994)
resub(36,2,"Shortening the long syllables","Shortening the long syllables moved them **toward** the normal range.")
setgroup(40,1,main="Wild-type song also re-emerges in a **social colony**. Fehér and colleagues founded an acoustically isolated colony with **one isolate male and three unrelated females**, so normal adult song was absent from the start.")
resub(40,1,"Their songs were recorded","Their songs were followed across the colony's first **five clutches**.")
resub(40,2,"By the later clutches","Colony juveniles also copied their **siblings' syllables** and the females' **long calls**, which made their songs more complex.")
resub(40,3,"With all these extra influences","Despite this social complexity, the colony moved toward wild-type song much as the one-to-one lineages did.")
resub(41,2,"Human language shows","The authors compare this to **deaf children in Nicaragua**, who created a new sign language without an existing model to copy.")
# Haesler et al. 2007 (doi:10.1371/journal.pbio.0050321)
resub(44,2,"Most of the infected cells","Infected cells included the FoxP2-positive **spiny neurons**, the most common cell type in Area X.")
resub(45,3,"FoxP2 regulates genes","Combining these two signals is a **candidate mechanism** for tuning song toward the tutor model.")
resub(45,3,"Lower FoxP2 is thought","Haesler and colleagues propose that FoxP2 levels in these neurons influence this tuning during learning.")
resub(46,3,"Female zebra finches prefer","The syllables that knockdown birds omitted did not differ acoustically from the ones they learned.")
# Poláček et al. 2013 (doi:10.1371/journal.pone.0078771)
resub(51,1,"Readiness to clean the nest","Tree sparrow pairs usually raise **three broods** a year, laying about **five eggs** each time.")
resub(51,3,"Clearing debris also removes","Tinbergen found that **black-headed gulls** also remove white, shell-like objects from their nests.")
resub(53,1,"Tree sparrow eggs are pale","Tree sparrow eggs have a light background with brown spots, and their color varies strongly from one female to another.")
resub(53,3,"Pale material stands out","Egg color and size differ so much between females that **88%** of eggs could be matched to the right clutch.")
resub(54,1,"The **common cuckoo**","In tree sparrows, the parasites are **other tree sparrows**, which lay eggs in their neighbors' nests.")
resub(55,2,"Hosts unable to remove","In the same experiment, three pairs **deserted** the nest at once, and one pair built a **new nest on top** of the clutch.")
setgroup(55,3,main="Breeding stage and sex also shaped removal. **White** objects went fastest during **incubation**, as hatching and its eggshells draw near.")
addsub(12,2,"Each wasp contributed **fifteen** digging attempts to every test condition.")
resub(2,1,"A female digs a burrow","A female digs a burrow in open sand, lays a single egg in the cell at its end, and kicks sand over the entrance to **hide it**.")
setgroup(2,2,main=S[2][1][0].replace("returning wasps still dug directly above","returning wasps still dug above"))
resub(8,3,"In one study, bats dropped","In one study, bats dropped **75%** of clicking tiger moths they caught.")
setgroup(18,1,main=S[18][0][0].replace("rising from their nest","from their nest"))
drop(18,3,"Their many small lenses")
addsub(12,3,"Ethograms allow related species to be compared **action by action**.")

# Lecture 0 V4: fact-check corrections and fill tuning applied on top of the chunk files.
from content_l0_v4 import S, TITLES, TAKEAWAYS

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

def dropx(n, text):
    for i, (m, s) in enumerate(S[n]):
        if text in s:
            S[n][i] = (m, [x for x in s if x != text]); return
    raise AssertionError((n, text))

# ---- FACT-CHECK CORRECTIONS ----
rep(39, "The study compared **six** larval fish species drawn from different families.", "The study compared **six** larval fish species, drawn to scale in its first figure.")
dropx(43, "Honey ants store food in the swollen bodies of special workers called **repletes**.")
rep(40, "A full hunt lasts about a second.", "A full hunt typically lasts **one to two seconds**.")
rep(53, "The dirtiest region at any moment wins the competition for the legs.", "Regions higher in a priority order are cleaned first, and as each becomes clean the next region gains control.")

# ---- FILL: new teaching sentences (fixed fonts) ----
addsub(3, 0, "Only a few animal groups, including **songbirds, parrots, hummingbirds**, bats, whales and humans, are known to learn new vocalizations.")
addsub(3, 1, "Starlings are famous mimics that copy other birds, car alarms and **human speech**.")
addsub(4, 2, "Greater mouse-eared bats often catch insects such as **beetles** from the ground as well as in the air.")
addsub(5, 0, "Visual signals such as foot flagging are rare in frogs and are found mostly in species that live by **noisy streams**.")
addsub(5, 1, "Foot flagging shows off the pale skin of the **webbing** between the toes.",
       "Toe trembling involves only the **toes** and moves little of the leg.")
addsub(5, 2, "Combining sound with a visual display makes a signal harder to **miss** in a noisy, cluttered place.")
addsub(6, 0, "Electric eels are not true eels but **knifefish**, related to the weakly electric fish of South America.")
addsub(6, 1, "Electroreceptors in the skin register the **distortions** a nearby object produces in the field.")
addsub(7, 1, "Shifting the corridors put **memory** in conflict with the nest's present layout.")
addsub(8, 0, "Green turtles feed along distant coasts and return to the same **nesting beaches** to lay eggs.")
addsub(8, 2, "Many animals, including **sea turtles, birds and salmon**, detect the Earth's magnetic field.")
addsub(9, 0, "Seal whiskers have a **wavy surface** that reduces the vibrations the seal's own swimming produces.")
addsub(10, 0, "The honeybee antennal lobe contains about **160 glomeruli**, compact clusters of synapses where sensory axons meet brain neurons.",
       "Each glomerulus collects input from sensory cells that carry the **same type** of odor receptor.")
addsub(10, 2, "Odor identity can be read from **which** neurons respond and **when** they respond.")
addsub(11, 0, "Birds-of-paradise live mainly in **New Guinea**, where males of different species perform strikingly different displays.",
       "Females choose mates by watching these performances closely.")
addsub(11, 2, "Detailed descriptions of behavior can therefore reveal **hidden species** that look alike in museum specimens.")
addsub(12, 0, "Females approach the call to find a **mate**, while midges approach it to find a **blood meal**.")
addsub(12, 2, "Signals often evolve from movements that first served **another purpose**, a process ethologists call **ritualization**.",
       "Limb movements of the little torrent frog may be at an early stage of this process.")
addsub(13, 0, "Bumblebees learned the task in **steps**, as the flower was moved farther behind the cover.",
       "Pulling the string requires the bee to grab it with its legs and **mouthparts** and walk backward.")
addsub(13, 2, "Learning a **visual rule** rather than a single string makes performance more robust to change.")
addsub(14, 1, "The two tabs required **opposite** movements that led to the same reward.")
addsub(14, 2, "Bumblebees can also learn to pull strings by **watching** trained nestmates.")
addsub(15, 0, "Porpoise clicks are **high-pitched** and very brief, which allows fine judgments of distance.",
       "Beaked whales hunt squid and fish at **great depths**, where little light penetrates.")
addsub(15, 1, "Like bats, these hunters speed up their clicks into a **buzz** as they close on prey.")
addsub(16, 2, "Peahens judge males partly by the **number of eyespots** and by how the train is displayed.")
addsub(16, 0, "The rattling train produces a **low-frequency sound** that peahens can detect.")
addsub(17, 0, "Darwin argued that expressions shared by humans and animals point to **common ancestry**.")
addsub(17, 2, "Drawings and photographs let readers check his descriptions against **images**.")
addsub(18, 2, "Bees learn to associate flower colors and patterns with **rewards**.")
addsub(20, 0, "Pavlov's dogs also salivated to other signals, such as **lights**, once those signals predicted food.")
addsub(20, 1, "Presenting the signal repeatedly **without** food gradually weakens the conditioned response, a process called **extinction**.")
addsub(20, 2, "Conditioning experiments became a standard way to measure **learning** across animals.")
addsub(21, 0, "Bees learn an odor after only **one to a few** pairings with sugar.")
addsub(21, 2, "When two cues compete, a strong cue can **overshadow** learning about a weaker one.",
       "Overshadowing is a well-known feature of conditioning in mammals as well.")
addsub(22, 0, "Bees that preferred the colored card over **every** gray showed that they saw its color.")
addsub(23, 0, "A dancer also passes **samples** of nectar and the scent of the flowers to the bees that follow her.")
addsub(23, 1, "As the sun moves across the sky, dancers **shift** the angle of their runs to match.",
       "A run straight downward indicates a flight **away** from the sun.")
addsub(23, 2, "Recruits that follow a dance arrive in the **general area** of the food and then search by scent and sight.")
addsub(24, 0, "Bees measure distance flown by the **optic flow**, the motion of the scene across their eyes.")
addsub(24, 2, "Path integration keeps a running estimate of the **home direction** throughout a trip.")
addsub(24, 1, "Bees that had only **followed a dance** corrected their heading as well as experienced foragers.")
addsub(25, 0, "Geese, ducks and chickens hatch with open eyes and can **walk** within hours, which makes early following possible.")
addsub(25, 1, "Lorenz famously raised goslings that followed **him** as if he were their parent.")
addsub(25, 2, "Early social experience can also shape an animal's later choice of **mates**.")
addsub(26, 0, "Chicks imprint readily on moving objects such as a **rotating** shape or a colored ball.")
addsub(26, 1, "The disc let a chick walk **as far as it wanted** while staying in place.")
addsub(26, 2, "The sensitive period for imprinting in chicks peaks within the **first days** after hatching.",
       "After it closes, chicks become wary of **unfamiliar** objects.")
addsub(27, 0, "Tinbergen shared the **1973 Nobel Prize** with Lorenz and von Frisch.")
addsub(27, 2, "Bites and approaches give separate measures of **aggression**.")
addsub(28, 0, "The four questions are often grouped as **proximate** (mechanism, development) and **ultimate** (function, evolution).")
addsub(29, 0, "The squid's giant axon conducts impulses **fast** because of its large diameter.")
addsub(29, 2, "Before this recording, many scientists thought the impulse simply **cancelled** the resting voltage.")
addsub(30, 0, "Hodgkin and Huxley measured currents using the **voltage clamp**, which holds the membrane at a chosen voltage.")
addsub(30, 2, "The same principles describe impulses in neurons of **every animal** studied, including humans.")
addsub(31, 0, "Weakly electric fish produce fields with an **electric organ**, usually made of modified muscle.")
addsub(31, 2, "Cave fish depend more heavily on **electrosensing** because their habitat has no light.")
for n, t in [(3, "Starlings are famous mimics that copy other birds, car alarms and **human speech**."),
             (5, "Toe trembling involves only the **toes** and moves little of the leg."),
             (8, "Many animals, including **sea turtles, birds and salmon**, detect the Earth's magnetic field."),
             (10, "Odor identity can be read from **which** neurons respond and **when** they respond."),
             (11, "Females choose mates by watching these performances closely."),
             (12, "Limb movements of the little torrent frog may be at an early stage of this process."),
             (20, "Conditioning experiments became a standard way to measure **learning** across animals."),
             (24, "Bees that had only **followed a dance** corrected their heading as well as experienced foragers."),
             (24, "Path integration keeps a running estimate of the **home direction** throughout a trip.")]:
    dropx(n, t)
rep(9, "Seal whiskers have a **wavy surface** that reduces the vibrations the seal's own swimming produces.", "Wavy whiskers reduce the **vibration** caused by the seal's own swimming.")
rep(22, "Bees that preferred the colored card over **every** gray showed that they saw its color.", "Choosing the color over **every** gray shows true color vision.")
rep(30, "The same principles describe impulses in neurons of **every animal** studied, including humans.", "The same principles apply to neurons in **all animals** studied.")

addsub(32, 0, "Each fish's frequency is so stable that it works like an individual **signature**.")
addsub(33, 2, "Their work established **behavior** itself as a subject for experimental biology.")
addsub(35, 0, "Purple frogs have a pointed snout and stout limbs suited to **burrowing**.",
       "Tadpoles develop in streams fed by the monsoon rains.")
addsub(35, 1, "Alternating calls lets each male be heard **without overlap**.")
addsub(36, 0, "Locusts form huge **swarms** that attract many birds of prey.")
addsub(36, 1, "Kites attacking a swarm approach from many **directions** and at many speeds.")
addsub(36, 2, "Gliding is a quick escape because the locust simply **stops** flapping and drops out of the bird's line.")
addsub(37, 2, "Looming detectors with similar properties occur in **flies, fish, birds** and mammals.")
addsub(38, 0, "Owls locate prey in **complete darkness** using hearing alone.")
addsub(38, 2, "Comparisons between related species reveal which traits accompany a **way of hunting**.")
addsub(39, 0, "Larval fish begin hunting within days of hatching, while they are only a few **millimeters** long.")
addsub(39, 2, "Different hunting styles reflect differences in **eye placement** and body shape.")
addsub(40, 0, "Both eyes then point at the prey, giving the larva **binocular** vision of the target.")
addsub(40, 2, "Zebrafish larvae are **transparent**, which allows their neurons to be imaged during behavior.")
addsub(41, 0, "Researchers can change the spot's **size**, speed and direction in each trial.",
       "Small spots trigger hunting, while large looming spots trigger **escape**.")
addsub(41, 1, "Fish react to virtual prey with the same eye and tail movements they use on **real prey**.")
addsub(41, 2, "The same approach is used in **virtual reality** experiments with flies and mice.")
addsub(42, 0, "These bats roost in caves and fly out at night to feed on **fruit**.")
addsub(42, 1, "The shifted perch put the bats' **memory** in conflict with what they sensed.")
addsub(42, 2, "In the light, vision helped the bats **correct** for the moved perch.",
       "Expectation is a form of **memory** that shapes where an animal directs its senses.")
addsub(43, 0, "These ants forage alone on hot ground in the **Australian** desert.")
addsub(43, 1, "Adding a board changed what the ants saw, and removing boards erased **familiar landmarks**.")
addsub(43, 2, "Scanning involves a series of short turns that sample the scene in **different directions**.",
       "After more trips through the changed area, the ants walk faster again as they **learn** the new view.")
addsub(44, 0, "Clicks are made by pulling the tongue sharply away from the **roof of the mouth**.")
addsub(44, 1, "A sharp, brief click produces a **clear echo** that is easy to separate from the click itself.")
addsub(45, 0, "A disk at the side reflects nearly as much sound as one **directly ahead**.")
addsub(45, 1, "The physics of sound emission sets the limits on what an echolocator can detect.")
addsub(45, 2, "Adjusting emissions to the task is a hallmark of **active sensing** in all echolocators.")
addsub(46, 1, "Functional imaging measures blood flow rather than **electrical activity** directly.")
addsub(46, 2, "In people blind from early life, the visual cortex can respond to **touch** and **sound**.")
addsub(47, 0, "Locusts have a looming-sensitive neuron that drives **escape jumps** and gliding.")
addsub(47, 2, "The same recordings can be repeated in many animals with **identical** stimuli.")
addsub(48, 1, "Larval zebrafish have about **100,000** neurons in their brains.")
addsub(49, 0, "A hunt unfolds within about a **second**, so precise timing matters.")
addsub(49, 2, "Testing those cells requires **changing** their activity and watching the behavior.")
addsub(50, 0, "Body parts such as the **ears**, nose, paws and tail make useful landmarks.",
       "Following many landmarks reveals how different body parts move **together**.")
addsub(50, 1, "Deep-learning tools such as **DeepLabCut** made pose estimation widely available.")
addsub(50, 2, "Errors are often largest when body parts **overlap** or move quickly.")
addsub(51, 0, "Desert ants navigate by **path integration** and memorized views of landmarks.")
addsub(51, 1, "The method works without placing **markers** on the ground.")
addsub(51, 2, "Reconstructed routes show how ants combine **exploration** with returning to known sites.")
addsub(52, 0, "Swapped identities would mix the flight histories of **two different** bees.")
addsub(52, 1, "Software predicts each bee's next position from its recent **speed and heading**.")
addsub(52, 2, "Three-dimensional paths show how bees approach a feeder from **above and below**.")
addsub(53, 0, "Flies clean themselves after contact with dust, pollen or **microbes**.")
addsub(53, 1, "Grooming movements are organized into **bouts**, each a run of the same action.")
addsub(53, 2, "Dust on the **head** wins out over dust on the body in the early part of grooming.")
addsub(54, 0, "Each bristle is served by a single **mechanosensory** neuron.")
addsub(54, 1, "Optogenetics allows neurons to be switched on with **millisecond** precision.")
addsub(54, 2, "Turning away from a touch can help a fly avoid **obstacles** and predators.")
addsub(55, 0, "Flies can see light, so a flash alone could cause them to **turn**.",
       "The experimental flies carried the light-sensitive protein in their **bristle neurons**.")
addsub(55, 1, "Controls lacked the light-sensitive protein or the chemical it needs to **work**.",
       "Light pulses reached the control flies in the same **random pattern**.")
addsub(55, 2, "Control comparisons are essential in every optogenetic experiment.")
addsub(56, 0, "Each species of electric fish produces pulses with a characteristic **shape** and rate.")
addsub(56, 1, "The electrodes recorded **continuously** for long periods without disturbing the fish.")
addsub(56, 2, "Night is when many electric fish are most **active**.")
addsub(57, 0, "Vampire bats roost in caves and hollow trees in groups that can number in the **hundreds**.")
addsub(57, 1, "The tags weighed only about **2 grams**, light enough for a small bat to carry.")
addsub(57, 2, "Bats that share food are often frequent **roost partners**.")
addsub(58, 0, "Lightweight recorders let researchers follow wild birds **continuously** for hours.")
addsub(58, 1, "Movement sensors reveal whether a bird is **flying**, feeding or resting when it calls.")
addsub(58, 2, "Machine learning makes it possible to sort **thousands** of calls automatically.")
addsub(59, 0, "African penguins live along the coasts of **South Africa** and Namibia.",
       "They feed on small schooling fish such as **anchovies** and sardines.")
addsub(59, 1, "Depth records showed each penguin's **dive profile**.")
addsub(59, 2, "Penguins are an endangered species whose food supply is threatened by **overfishing**.")
# ---- unsupported or uncertain additions removed or hedged ----
rep(57, "The tags weighed only about **2 grams**, light enough for a small bat to carry.", "The tags were light enough for a **small bat** to carry.")
rep(16, "The rattling train produces a **low-frequency sound** that peahens can detect.", "Dakin and colleagues found that the train vibrates near its **resonant frequency**, which makes the shaking efficient.")
dropx(16, "Peahens judge males partly by the **number of eyespots** and by how the train is displayed.")
dropx(43, "After more trips through the changed area, the ants walk faster again as they **learn** the new view.")
dropx(45, "A disk at the side reflects nearly as much sound as one **directly ahead**.")
rep(55, "Controls lacked the light-sensitive protein or the chemical it needs to **work**.", "Controls lacked a **working** light-sensitive protein in those neurons.")
# ---- trims for A overflow ----
dropx(8, "Green turtles feed along distant coasts and return to the same **nesting beaches** to lay eggs.")
rep(9, "Wavy whiskers reduce the **vibration** caused by the seal's own swimming.", "Wavy whiskers damp **self-made** vibration.")
dropx(42, "Expectation is a form of **memory** that shapes where an animal directs its senses.")
dropx(44, "A sharp, brief click produces a **clear echo** that is easy to separate from the click itself.")
dropx(54, "Turning away from a touch can help a fly avoid **obstacles** and predators.")
dropx(56, "Night is when many electric fish are most **active**.")
dropx(58, "Lightweight recorders let researchers follow wild birds **continuously** for hours.")
addsub(24, 1, "Both groups corrected their heading after the **detour**.")
# ---- style and repetition fixes ----
rep(6, "A **conductor** lets electric current pass through it readily", "A **conductor** allows electric current to pass through it readily")
rep(7, "Combining memory, odor and gravity lets a worker navigate", "Combining memory, odor and gravity allows a worker to navigate")
rep(11, "perform strikingly different displays", "perform very different displays")
rep(27, "A **wire enclosure** lets a male approach another fish", "A **wire enclosure** allows a male to approach another fish")
rep(35, "Alternating calls lets each male be heard **without overlap**.", "Alternating calls allows each male to be heard **without overlap**.")
rep(40, "The larva's small size lets the whole hunt fit", "The larva's small size allows the whole hunt to fit")
rep(52, "Keeping identities lets researchers follow each bee **through** an encounter.", "Keeping identities allows researchers to follow each bee **through** an encounter.")
rep(46, "Sighted control participants did not show this pattern.", "The echo-related response was specific to the **blind experts**.")
rep(27, "Tinbergen shared the **1973 Nobel Prize** with Lorenz and von Frisch.", "Tinbergen moved from the Netherlands to **Oxford** in 1949.")
rep(51, "Desert ants forage alone on hot ground, often **far** from the nest.", "Desert ants can travel **tens of meters** from the nest on a single foraging trip.")
# ---- fill top-ups ----
rep(8, "turtles carrying magnets followed **less efficient** paths.", "turtles carrying magnets followed **less efficient** paths toward the island.")
addsub(16, 1, "Darwin used the breeding of **domestic pigeons** as evidence that traits change across generations.")
rep(43, "These movements give additional views of nearby **landmarks**.", "These movements give additional views of nearby **landmarks**, which the ant compares with its memory.")
rep(44, "and most of its energy travels **forward**.", "and most of its energy travels **forward**, in the direction the speaker faces.")
rep(54, "Neurons at the bristles carry this information inward.", "Neurons at the bristles carry this information inward to the **ventral nerve cord**.")

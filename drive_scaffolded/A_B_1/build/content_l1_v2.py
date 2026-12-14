# Lecture 1 scaffolded, Version 2: same facts as content_l1.py, rewritten so every sentence
# leads into the next and every group follows from the one before it.
# Each slide = 3 groups of (lead sentence, supporting sentences). **bold** key terms, *italic* species.

from content_l1 import TITLES  # slide titles are unchanged from Version 1

S = {}

S[2] = [
("**Neuroethology** studies how nervous systems produce the behaviors animals use to solve natural tasks.",
 "One such task belongs to the solitary digger wasp *Microbembex monodonta*, which carries food back to a nest whose entrance it has buried under sand. Every return therefore ends with the wasp landing on one precise spot in open sand. Cormons and Zeil used this landing to find out which senses guide the final approach to the nest."),
("To separate vision from the other senses, they covered nests with **transparent covers**.",
 "A clear cover keeps the surrounding scene visible while blocking smell, touch and other local cues at the entrance. Even under a sealed tray 5.9 × 5.9 cm wide, returning wasps landed on the cover and tried to dig directly above the hidden entrance. Because the wasps stayed accurate with every nonvisual cue sealed off, the guiding information had to come from what they saw."),
("Digging is useful here because a **behavior** is an observable action whose sensory causes can be tested in the intact animal.",
 "Each digging attempt marks the place where the wasp expects its nest, so its position measures where the animal places its goal. By changing what the wasp can sense and recording where it digs, the experimenters tied a sensory input to a specific action. That behavioral result then tells a neural study of nest finding which sensory system to examine."),
]

S[3] = [
("In 1963, Tinbergen organized the study of behavior around **four questions**.",
 "The first two, **causation** and **ontogeny**, ask which processes produce a behavior and how it develops within an individual. The other two, **survival value** and **evolution**, ask how the behavior affects survival and how it arose across lineages. Since each question calls for its own kind of evidence, a complete account of a behavior answers all four."),
("Barber and colleagues answered two of these questions for **anti-bat ultrasound** in moths.",
 "First, they played recorded bat calls to moths and noted which species answered with ultrasonic sound. Then they mapped sound production onto a **molecular phylogeny**, a tree of relationships built from genetic data. On that tree, anti-bat sounds appeared in 52 of 252 tested genera, scattered across many branches."),
("Each of these two methods addresses a different question about the same behavior.",
 "Playback addresses causation, because the bat call is a stimulus that triggers sound production in the moment. The phylogeny addresses evolution, because the spread of the trait across related groups records its history. By combining both in one study system, the moth work follows Tinbergen's argument that ethology gains its strength from integrating the four questions."),
]

S[4] = [
("**Causation**, or mechanism, concerns the events inside and around an animal that produce an action.",
 "To study the causes of nest finding, Cormons and Zeil trained returning wasps with three cork landmarks placed around a hidden nest. While the wasps were away, they shifted the whole cork arrangement by 3.4 to 6.75 cm. The real burrow stayed where it was, so the landmarks and the goal now pointed to different places."),
("When the wasps returned, they began digging where the shifted corks placed the nest.",
 "Their first attempts landed beside the moved landmarks, away from the true entrance. Only after these misplaced attempts did the wasps correct their search and enter the burrow. Because moving the visual cue moved the start of the search, the cue is a cause of where digging begins."),
("The corks served as **cues**, pieces of information an animal uses to guide a behavior.",
 "A displacement test moves one cue while the goal stays fixed, so any shift in behavior must follow that cue. In this way the design isolates the cause of a response inside the intact animal. For the wasp, it identifies nearby objects around the entrance as the cues that set the location of the first dig."),
]

S[5] = [
("**Ontogeny** is the development of an individual's behavior and of the machinery that produces it.",
 "To study the ontogeny of song, Fehér and colleagues raised male zebra finches, *Taeniopygia guttata*, without access to adult male song. The birds lived in sound-isolated chambers from day 30 to day 120 after hatching, which covers the period when young males normally learn from an adult tutor. Once adult, their songs were compared with songs recorded in established colonies."),
("These song-deprived males developed **isolate song**, a distinct adult form.",
 "In isolate song, syllables were often prolonged or stuttered, and their order was less regular than in colony song. Even so, every bird developed a full song, which means that singing itself emerged without a tutor. What the tutor supplies, then, is the form that the song takes."),
("That form is built from **syllables**, the recurring acoustic units of birdsong.",
 "In normal development, a young male hears adult song, stores a memory of it, and gradually shapes his own syllables to match that memory. Isolation removes the model during this learning period while leaving the vocal system intact. As a result, isolate song reveals what the developing song system produces when it receives no model to copy."),
]

S[6] = [
("**Survival value**, often called biological function, concerns how a behavior affects survival and reproduction.",
 "To study the function of moth ultrasound, Barber and colleagues played bat echolocation calls to moths and recorded the sounds the moths produced in reply. They then measured the acoustic properties of each reply. In addition, they offered the moths to bats to find out which species the bats would eat."),
("The recorded replies were centered near **65 kHz**, within the **ultrasonic** range that bats use and hear.",
 "Ultrasound is sound above the frequency range humans can hear, so these replies are aimed at the bat's hearing. The feeding tests then split the sound producers into two groups: **unpalatable** moths that bats rejected, and moths that bats readily ate. That split matters for function, because a warning sound protects best when a real defense stands behind it."),
("Function is therefore assessed by measuring what a behavior does for the animal.",
 "For an unpalatable moth, a sound that bats learn to pair with a bad meal can stop an attack before it reaches the moth. For a palatable moth, a similar sound protects by resembling the sound of a defended species. Using the palatability results, Barber and colleagues matched each sound with one of these candidate defensive functions."),
]

S[7] = [
("**Evolutionary history** concerns how a trait originated and changed across generations and **lineages**, lines of ancestral and descendant populations.",
 "To trace that history for moth ultrasound, Barber and colleagues placed their playback results on a phylogeny of **Lepidoptera**, the order of moths and butterflies. Mapping sound production onto this tree reveals where the trait appears among related groups. The resulting map placed anti-bat ultrasound in many parts of the order."),
("Because sound production appeared on many separate branches, the authors inferred that it arose multiple times.",
 "The trait was spread widely instead of clustering in one familiar moth group. Within this map, the authors also found evidence of possible **sonar jamming** in at least six subfamilies. They identified these candidates using **duty cycle**, the fraction of time filled with sound, as the acoustic indicator."),
("Repeated, independent origins are the signature of **convergent evolution**, which produces similar traits in separate lineages.",
 "When many unrelated moth groups make similar anti-bat sounds, bat predation has favored the same defensive solution again and again. Reconstructing such a history combines traits measured in living species with their genetic relationships. Through this comparative method, Tinbergen's evolution question can be answered even for behaviors that leave no fossils."),
]

S[8] = [
("Every acoustic defense starts with detection, since a moth answers a bat after its **ears** pick up the bat's sonar.",
 "Barber and colleagues report ears in about 85% of Macroheterocera species, placed on different body regions across the order, including the mouthparts in hawkmoths. From this distribution, the authors propose that moth ears first served as general monitors of environmental sound. Only later were they **co-opted**, or recruited to a new use, for detecting bat cries."),
("If that proposal is right, the ear's present use and its origin answer two different Tinbergen questions.",
 "Detecting bats is the ear's current survival value, which can be measured in living moths. Its origin, by contrast, is inferred from how ears are distributed across lineages. An organ that evolved for one use and now serves another therefore separates survival value from evolution especially clearly."),
("The bat's hearing also shapes the sound the moth makes.",
 "Moth clicks centered near 65 kHz fall within the band where most bats hear best, so the attacker is likely to hear them. Some moths click at an even later stage: three subfamilies clicked when handled. Since bats often strike prey with a wing or tail membrane and pass it to the mouth before biting, a click made at contact can still change the outcome of a capture."),
]

S[9] = [
("**Proximate explanations** describe how a behavior is produced and how its machinery develops.",
 "A clear example comes from Haesler and colleagues, who reduced the expression of **FoxP2**, a **transcription factor** that regulates the expression of other genes. They targeted it in zebra finch **Area X**, a basal ganglia **nucleus** involved in song learning. A nucleus is a defined group of neurons within the brain, so the manipulation was confined to one small brain region."),
("They timed the manipulation to come before song learning began.",
 "Viral injections into Area X were made on day 23 after hatching, a week before each bird joined a tutor on day 30. Once the birds were adult, the knockdown birds had copied their tutors' songs less completely and less accurately than control birds. A molecular change in one nucleus during development thus altered vocal behavior weeks later."),
("This result places development inside the proximate account of behavior.",
 "Tinbergen's causation and ontogeny questions both ask how a behavior comes about within the animal, one on a short timescale and one on a long timescale. The FoxP2 experiment spans both, because a gene acting in juvenile Area X shapes the song an adult produces. For this reason causation and ontogeny form the **proximate** half of Tinbergen's framework, while survival value and evolution form the **ultimate** half."),
]

S[10] = [
("The **ultimate** half addresses the consequences of a behavior and its evolutionary history.",
 "To approach both, Barber and colleagues recorded the anti-bat sounds of a moth community in Ecuador. When they grouped these sounds by acoustic similarity, five clusters emerged. Several of those clusters contained both palatable and unpalatable moths."),
("Clusters that mix palatable and unpalatable moths point to **mimicry**, resemblance between the signals of different organisms that changes how a receiver responds.",
 "A palatable moth whose sound resembles that of a defended species benefits from bats' learned avoidance of the defended one. Under this account, a bat that learns to avoid one sound goes on to avoid every moth producing a similar sound. The mixed clusters are exactly the pattern this account predicts."),
("Present function and origin are still separate parts of an ultimate explanation.",
 "A sound can arise for one reason and later gain a new function, just as moth ears did. Separate lineages can also converge on similar sounds because bats favor the same signal in each. Explaining the moth community therefore combines tests of bat behavior, which reveal present function, with phylogenetic reconstruction, which reveals origins."),
]

S[11] = [
("Tinbergen traced ethology to **comparative studies** of behavior.",
 "In his 1963 account, he named Whitman (1898, 1919), Heinroth (1911), Huxley (1914, 1923) and Lorenz (1937) as founders of the field. These workers described behavior patterns carefully and compared them across related species. Building on their work, Tinbergen defined ethology as the biological study of behavior, a field broader than the study of innate acts."),
("Within that field, Tinbergen described a movement from **description** toward **experimental analysis**.",
 "Careful observation of natural behavior comes first, because it defines the behavior and the context in which it occurs. Once the behavior is defined, experiments can test which factors cause it. Tinbergen's own field work on digger wasps followed this sequence, first observing nest returns and then moving objects around the nest."),
("Cormons and Zeil applied the same sequence to *Microbembex monodonta*.",
 "After observing nest returns, they used three kinds of manipulation: moving landmarks, blocking the distant view with a barrier, and covering the nest to mask smell and touch. Each manipulation changed one source of information while the nest stayed in place. In this way, the 2023 study extends Tinbergen's earlier landmark experiments directly."),
]

S[12] = [
("Every such experiment needs an **operational definition**, a statement of exactly how a behavior is measured.",
 "Cormons and Zeil defined the location of search as the position of visible digging attempts. Because each attempt leaves a mark in the sand, a returning wasp leaves a physical record of where it searched. The experimenters then measured the positions of these marks relative to the true burrow."),
("Recording those positions turns a field observation into numbers.",
 "Centimeter grids in the apparatus allowed every digging attempt to be placed on a map around the hidden goal. Repeated attempts in each condition then built up a distribution of search positions. The center of that distribution measures where the wasp expects the nest, and its spread measures how precisely the wasp searches."),
("Digging is one item in the wasp's **ethogram**, the systematic catalog of a species' behavioral repertoire.",
 "Classical ethology began with ethograms that describe the full set of actions a species performs. A focused study then selects one action from that repertoire and defines its measurable features. By choosing an action that marks the animal's goal, the wasp experiments gained a precise readout of navigation."),
]

S[13] = [
("A **landmark** is a feature of the surroundings that provides positional information.",
 "To test landmark use, Cormons and Zeil placed cork stoppers 3.5 cm high around wasp nests. The wasps then left and returned several times with the corks in place, which gave them the chance to learn the arrangement. Once the wasps had learned it, the experimenters shifted the whole arrangement as a unit."),
("On their next return, the wasps dug first where the nest should be relative to the moved corks.",
 "Their digging marks shifted with the landmarks, away from the unchanged burrow. After these first attempts, the wasps often flew around the misleading arrangement for two to three minutes. That search flight ended with the wasps correcting their position and finding the real entrance."),
("This sequence of responses reveals two sources of guidance.",
 "The first dig follows the local landmarks, which dominate the wasp's estimate at the moment of arrival. The correction that follows comes from other information in the scene, which the shift left unchanged. Recording the first attempt separately from final success therefore exposes a **cue conflict**, a competition between information sources that now point to different places."),
]

S[14] = [
("The **snapshot model** explains this conflict by proposing that an insect stores a view of the scene seen from its goal.",
 "When the insect returns, it moves so as to shrink the mismatch between that stored view and its current view. Because image difference grows steadily with distance from the goal, each step that reduces the mismatch brings the insect closer. Repeating this step leads the insect to the spot where the two views agree."),
("Shifting the corks moves the place where the nearby part of the scene matches.",
 "Close to the nest, nearby objects sweep across the eye faster than distant ones as the wasp moves, so they strongly control where the match is best. The stored view is therefore **relational**, specifying where the entrance lies relative to visible objects. It contains no image of the entrance itself, which the wasp had buried under sand."),
("The same model also predicts the later correction.",
 "Since the distant scene stayed in place when the corks moved, the wider panorama still matched the stored view at the true burrow. After the first dig misses, this remaining mismatch pulls the search back toward the real entrance. Cormons and Zeil also noted that wasps searching in front of their burrows tend to stop slightly short of the goal, which may protect them against overshooting it."),
]

S[15] = [
("The wider scene that the correction relies on is the **visual panorama**, the broad view that surrounds an animal.",
 "To test its role, Cormons and Zeil first trained wasps with a local arrangement of cubes around the nest. They then set up an opaque barrier 100 × 60 cm in size, 50 cm behind the nest. This barrier blocked much of the distant scene that a wasp sees as it approaches."),
("Without the barrier, the wasps followed the shifted cubes, but with the barrier present the same wasps neither dug nor hovered at the cube center.",
 "Throughout these trials the cubes stayed fully visible, and the wasps still reached the area around the nest. What changed was the distant view behind the nest. Blocking that view therefore abolished the wasps' use of the nearby landmarks."),
("In other words, **context** controls the use of a cue.",
 "A change in the surroundings altered how the wasp responded to landmarks that were themselves unchanged. The cubes guided search when the panorama in which they had been learned was intact, and they lost their effect when it was hidden. Nearby and distant features therefore form parts of one remembered scene."),
]

S[16] = [
("To check whether the barrier erased the landmark memory, Cormons and Zeil ran a **reversal test**, restoring the earlier condition to see whether the earlier behavior returns.",
 "Before the barrier went up, wasps had followed the shifted cube configuration with the distant view intact. Once the barrier blocked that view, they stopped following the cubes. The experimenters then removed the barrier and recorded the following returns."),
("As soon as the panorama was restored, landmark use returned.",
 "Eight wasps had followed the cubes after the first shift, none followed them with the barrier present, and nine followed them after the barrier was removed. A wasp counted as following when it dug or hovered at the location predicted by the cubes. On their return after removal, the wasps pinpointed the cube-defined position at once."),
("Because recovery was immediate, the wasps had kept their landmark memory while the barrier stood.",
 "The stored information about the cubes survived the barrier trials intact. What the barrier changed was whether that memory guided search, through its effect on the view. Visual context therefore **gates** access to a stored landmark memory."),
]

S[17] = [
("These results bear on two models of how distant and nearby cues share the work of homing.",
 "In a **sequential model**, the distant scene guides the wasp into the nest area, and local landmarks then take over for the final approach. In a **simultaneous model**, both kinds of cue belong to one stored scene that must match as a whole. The barrier experiment distinguishes the two because they predict different behavior when the far scene is blocked."),
("The barrier results match the simultaneous model.",
 "With the far scene blocked, every tested wasp still reached the nest area, so the first stage of a sequential scheme was complete. The learned cubes also stood in plain view, yet none of the wasps dug or hovered at the cube center. Cormons and Zeil take this as support for an earlier proposal, made for a related digger wasp, that homing wasps use distant and local cues at the same time."),
("Observations after heavy rain fit the same picture from the other direction.",
 "Rain pits the sand and changes the local features around nests while leaving the distant scene the same. After rain, wasps dug persistently over a broad area defined by the distant cues and eventually found the burrow by trial and error. Distant cues therefore narrow the search to a region, and local cues within an intact scene narrow it to a point."),
]

S[18] = [
("Vision is one candidate guide, so the other senses were tested with **masking controls**, which remove access to a candidate source of information.",
 "Cormons and Zeil covered nest entrances with combinations of plexiglass, paper, cloth and frames. These covers changed access to **sand relief**, the small variations in surface shape around a nest. At the same time, they blocked odors and any sound or vibration coming from the burrow."),
("Under every cover, the wasps still searched within a few centimeters of the true entrance.",
 "Covers raised 0.3 cm and 0.6 cm above the sand gave the same result. Removing several candidate local cues at once left localization accuracy unchanged. As a result, the search distributions stayed centered on the hidden burrow."),
("These covers also addressed specific proposals from earlier work.",
 "Earlier authors had suggested that wasps feel the looser sand over the burrow, and Cormons and Zeil also considered that a wasp might sense changes in airflow, or in the echoes of its own wingbeats, over the hollow burrow. The covers placed a physical barrier between the wasp and each of these signals. Accurate search above the covers therefore placed the guiding information in the visible surroundings."),
]

S[19] = [
("The strongest version of this test asks about **sensory sufficiency**: whether one source of information can support a task when every other source is removed.",
 "For this test, Cormons and Zeil placed a transparent inverted tray over each hidden nest. They pushed its walls into the sand to make an essentially airtight seal. The tray measured 5.9 × 5.9 cm and stood 3.4 cm high."),
("Returning wasps tried to dig over the entrance, away from the tray edges.",
 "The edges are where odor or air escaping from the burrow would be strongest, so a nonvisual guide would have drawn digging there. Instead, digging centered over the entrance, which the wasps could locate only through the view seen through the clear plastic. The transparent tray thus kept the whole visual scene available while sealing the nest surface."),
("From this result, the final approach to the nest is **visually guided**.",
 "Under the sealed tray, smell, sand texture, airflow and sound from the burrow were all removed, and accuracy remained. Vision therefore suffices for the last centimeters of the homing journey in this wasp. The title of the study states the conclusion directly: these digger wasps rely exclusively on visual cues when pinpointing their nest entrances."),
]

S[20] = [
("The barrier and tray experiments answer two different questions, because a cue is **necessary** if removing it abolishes a behavior and **sufficient** if the behavior persists when that cue is the sole one available.",
 "These two claims require opposite manipulations. The barrier removed part of the visual scene and abolished landmark use, which tests necessity. The covers and the sealed tray removed nonvisual local information and spared vision, which tests sufficiency."),
("Combining the two designs gives one result for the final approach.",
 "Blocking the far scene ended landmark use, while masking smell, sand relief, sound and airflow left accuracy unchanged. The visual panorama is therefore needed, and vision is enough. This reliance on vision fits the nest itself, since burrow entrances in this species are closed and camouflaged and offer no visible opening."),
("That camouflage leads the authors to propose an **ultimate** reason for this **proximate** arrangement.",
 "A scent mark at the entrance could guide parasites and predators to the hidden brood, whereas a memorized view is private information. Wind-shifted sand would also quickly degrade any chemical mark. Navigating by vision thus keeps the camouflaged nest concealed from enemies that hunt by smell."),
]

S[21] = [
("All of these wasp results describe behavior at one **level of analysis**, the scale at which a mechanism is described.",
 "Levels range from the intact animal through **circuits**, connected networks of neurons, and single neurons down to the membrane of one cell. Neuroethology moves across these levels to explain how a natural behavior is produced. Each level adds a different part of the explanation."),
("At the level of the whole animal, Cormons and Zeil measured where and how precisely wasps searched.",
 "Across masking conditions, digging stayed centered near the burrow with characteristic errors of a few centimeters. The spread of attempts also stayed similar whether or not local nonvisual cues were available. Together these measurements give a precise behavioral description of the information the wasp uses."),
("The snapshot model then describes the wasp's task as a **computation**.",
 "Comparing a stored view with the current view is a computation carried out by the visual system. Tinbergen argued that physiology and behavior share causal questions at different levels. The behavioral result specifies what must be computed, and the membrane studies of Hodgkin and Huxley explain how single neurons generate the electrical signals that every circuit uses."),
]

S[22] = [
("Those electrical signals depend on the **membrane potential**, the voltage difference across a cell membrane.",
 "In 1952, Hodgkin and Huxley described the current crossing the membrane of the squid giant axon. They divided this current into a **capacitive current**, which charges the membrane, and **ionic currents** carried mainly by sodium and potassium. The capacitive part arises from **capacitance**, the charge stored across the thin membrane."),
("To describe the ionic part, they used **conductance**, a measure of how readily current flows through a pathway for a given driving force.",
 "Their equivalent circuit places a membrane capacitance in parallel with a sodium conductance, a potassium conductance and a small leak conductance. The leak carries a small current made up mostly of other ions, such as chloride. The values for the sodium and potassium conductances, which change over time, came from **voltage-clamp** experiments."),
("With this circuit, the model explained electrical excitation through measurable membrane processes.",
 "Changing conductances to sodium and potassium generate the nerve impulse. Physically, these conductances correspond to **ion channels**, membrane pathways through which ions cross, and each conductance in the circuit describes the combined behavior of many such pathways. Because it ties the impulse to measurable pathways, the Hodgkin and Huxley description became the foundation for analyzing excitable cells throughout the animal kingdom."),
]

S[23] = [
("Those conductances were measured with a **voltage clamp**, which holds membrane voltage at a value set by the experimenter and measures the current needed to keep it there.",
 "Hodgkin and Huxley used the clamp to step the squid axon membrane from rest to new fixed voltages. Each step produced a characteristic pattern of current over a few milliseconds. These current records became the raw data for the whole analysis."),
("From the separately measured conductances, the model then predicted the clamp currents.",
 "At 4°C, Hodgkin and Huxley calculated the current expected at each voltage step from the sodium, potassium and leak components. The calculated traces matched the recorded traces in size and timing across the voltage steps. To make records comparable, currents were expressed as **current density**, current per unit area of membrane."),
("Each clamp record has an early **inward** phase followed by a later **outward** phase.",
 "The early inward current is carried by sodium entering the axon. After it comes a delayed outward current carried by potassium leaving the axon. Because the two phases are separated in time, each ionic component could be studied on its own."),
]

S[24] = [
("The clamp was needed because, in a free membrane, voltage and ionic current drive each other.",
 "A voltage change alters conductances, the altered conductances change the current, and that current shifts the voltage again. During a natural spike, for example, sodium conductance rises because voltage rises, and voltage rises because sodium conductance rises. Any recording of a free spike therefore captures only the combined result of this loop."),
("The voltage clamp opens this loop.",
 "Its **feedback amplifier** compares the membrane voltage with a command value and injects whatever current cancels the difference. Charging the membrane to the new voltage takes a brief pulse of capacitive current. Once that pulse is over, the injected current equals the ionic current crossing the membrane."),
("Holding voltage fixed also fixes the **driving force** on each ion.",
 "At a constant voltage, the distance from each ion's equilibrium potential stays constant. Any rise in current at that voltage must then come from a more open pathway, that is, from a rise in conductance. This reasoning allowed Hodgkin and Huxley to convert current records into the time courses of sodium and potassium conductance."),
]

S[25] = [
("The first of those time courses is the potassium response to **depolarization**, which makes the inside of the membrane less negative.",
 "Hodgkin and Huxley measured potassium conductance during a 25 mV depolarization and again after **repolarization** returned the voltage to rest. For this measurement, the axon was bathed at 21°C in choline seawater, a solution with its sodium replaced. Under these conditions, the recorded current was carried mainly by potassium."),
("During the depolarization, potassium conductance rose after a **delay**, and after repolarization it fell.",
 "The rise followed an S-shaped time course, slow at first and then faster. The fall, in contrast, was a smooth exponential decline that began at once. Since the two time courses differed in shape, the conductance depended on the membrane's recent history as well as its present voltage."),
("To capture this history, Hodgkin and Huxley introduced a **gating variable**.",
 "They wrote potassium conductance as a maximum value multiplied by the fourth power of a variable, n, which rises and falls at voltage-dependent rates. Raising n to the fourth power produces the delayed, S-shaped rise, while the decline stays a simple exponential. The variable n thus became a model of the gates that open and close potassium channels."),
]

S[26] = [
("Whether a conductance pushes the voltage up or down depends on the **electrochemical gradient** of its ion, the combined push of concentration difference and voltage.",
 "Sodium is more concentrated outside the axon and potassium inside. As a result, at the resting voltage sodium flows inward and depolarizes the membrane. Potassium, flowing outward, drives the membrane toward a more negative potential."),
("For each ion, the gradient vanishes at its **equilibrium potential**, the voltage at which electrical and concentration forces balance.",
 "Sodium's equilibrium potential is strongly positive and potassium's is negative, so they sit on opposite sides of rest. The **driving force** on an ion is the distance between the membrane voltage and this value. Current through a conductance therefore grows with both the conductance and the driving force."),
("These gradients explain why replacing external sodium with **choline** isolates the potassium current.",
 "Choline is a cation that keeps the ionic strength of the solution while staying out of the sodium pathway. Removing external sodium therefore removes the early inward current and leaves the potassium gradient intact. By comparing currents with and without external sodium, Hodgkin and Huxley split the total current into its sodium and potassium parts."),
]

S[27] = [
("The potassium response also shows **voltage dependence**, meaning that the membrane potential controls how the process behaves.",
 "To measure it, Hodgkin and Huxley recorded potassium conductance in one squid axon at about 6 to 7°C. They imposed depolarizations ranging from 6 to 109 mV. Each voltage step produced its own conductance curve."),
("Across these steps, larger depolarizations produced larger and faster rises in potassium conductance.",
 "With small steps, the conductance rose slowly to a low level. With large steps, it rose quickly to a high level. Both the size and the speed of the potassium response therefore grew with the strength of depolarization."),
("A single kinetic description reproduced all of these curves.",
 "Hodgkin and Huxley compared the experimental points with curves calculated from one common set of equations. In those equations, voltage-dependent rate constants set the speed and size of the rise at each voltage. One voltage-controlled process thus accounts for potassium conductance across the full range of voltages tested."),
]

S[28] = [
("Sodium conductance behaves differently because it undergoes **inactivation**, a decline in conductance while the depolarization that opened it continues.",
 "Hodgkin and Huxley estimated sodium conductance during maintained depolarizations from 6 to 109 mV. At each voltage, sodium conductance rose rapidly and then declined while the voltage stayed constant. Potassium conductance, by contrast, stayed high for as long as the depolarization lasted."),
("This rise and fall comes from two processes with different speeds.",
 "**Activation** is fast and increases the ability of the sodium system to carry current. Inactivation is slower and reduces that availability over time. Hodgkin and Huxley therefore modeled sodium conductance as an activation variable, m, raised to the third power and multiplied by an inactivation variable, h."),
("Because of inactivation, the sodium current is brief.",
 "The membrane can remain depolarized while the inward sodium current shuts itself off. The same voltage can therefore produce different sodium conductances, depending on how long the membrane has been depolarized. Larger depolarizations sped up both processes, so the conductance peaked sooner and declined sooner."),
]

S[29] = [
("With sodium and potassium kinetics in hand, Hodgkin and Huxley could calculate an **action potential**, a brief, regenerative change in membrane voltage.",
 "They combined the measured kinetics with the membrane capacitance and used the equations to calculate how the membrane responds to brief stimuli. They then compared these calculated responses with recordings from the squid axon. The comparison tested whether the separate measurements were enough to produce a real spike."),
("The model reproduced the **threshold** for firing.",
 "At 6°C, initial depolarizations of 6 and 7 mV produced different calculated outcomes, one decaying back toward rest and the other producing a spike. Larger stimuli produced full spikes after shorter delays. Above threshold, spikes started by different stimuli converged on nearly the same trajectory."),
("That convergence reflects **regeneration**, in which a voltage change recruits processes that amplify that same change.",
 "Once regeneration begins, the size and shape of the spike depend on the membrane's properties instead of on the stimulus. This property makes the action potential an **all-or-none** event, the same size each time it fires in a given axon. Because the calculated spikes matched recorded spikes in shape and timing, the 1952 model gave the first quantitative account of the nerve impulse."),
]

S[30] = [
("Regeneration starts when a small depolarization opens some sodium conductance and the entering sodium depolarizes the membrane further.",
 "That added depolarization opens still more sodium conductance. This **positive feedback**, in which an effect strengthens its own cause, drives the rising phase of the spike. The rise continues as long as inward sodium current exceeds the outward potassium and leak currents opposing it."),
("**Threshold** is the voltage at which that balance tips.",
 "Just below threshold, outward current wins and the membrane returns to rest. Just above it, inward current wins and the rise runs to completion. A tiny difference in starting voltage can therefore produce an all-or-none difference in outcome, as with the 6 and 7 mV stimuli."),
("Because threshold is set by this balance of currents, anything that shifts the balance moves it.",
 "Increasing outward current or reducing available sodium conductance raises the voltage needed for inward current to win. The same two slower processes also end the spike: sodium inactivation removes the inward drive, and delayed potassium activation increases outward current. Sodium activation is fast enough to produce the rise before these slower processes catch up."),
]

S[31] = [
("A spike at one point must then travel, a process called **propagation**, the spread of an impulse along a nerve fiber.",
 "To model it, Hodgkin and Huxley extended their membrane equations to include **longitudinal current**, the current flowing inside the axon between neighboring regions. Current from an excited region spreads to the adjacent region and depolarizes it to threshold. That region then generates its own spike, so the impulse travels at full size."),
("The extended model predicted the speed of the impulse.",
 "For a propagated response at 18.5°C, the calculated waveform closely matched the recorded spike. The calculation gave a conduction velocity of 18.8 m/s. In the same fiber, the measured velocity was 21.2 m/s."),
("Conduction speed depends on the fiber's structure as well as on the membrane's kinetics.",
 "Hodgkin and Huxley computed the velocity from the membrane kinetics, the axon's radius and the resistance of its internal fluid. Current spreads farther and faster inside a wide axon, because its internal resistance is low. The large diameter of the squid giant axon is therefore the reason it conducts impulses so quickly."),
]

S[32] = [
("After an impulse passes, the membrane enters a **refractory period**, an interval when a second spike is impossible or needs a stronger stimulus.",
 "To measure this period, Hodgkin and Huxley applied a second stimulus at different delays after a first spike. These experiments and the matching calculations were made at 6°C. The calculated responses were then compared with recordings from the squid axon."),
("In both, responsiveness recovered gradually after each spike.",
 "Early second stimuli produced little regenerative response. Later stimuli produced progressively larger responses, and spikes during partial recovery had altered shapes. The calculated responses followed this same recovery pattern in the recorded traces."),
("Refractoriness comes from two states left over from the first spike.",
 "Potassium conductance stays elevated for a while, which increases outward current, and sodium inactivation takes time to wear off, which leaves fewer sodium pathways available. While both states are strong, during the **absolute refractory period**, no stimulus produces a full spike. As they fade, during the **relative refractory period**, a stronger stimulus does."),
]

S[33] = [
("Refractoriness explains why a propagating impulse moves in one direction, even though current from an active region spreads along the axon both ways.",
 "Ahead of the impulse, the membrane is rested, so the spreading current brings it to threshold and it fires. Behind the impulse, sodium conductance is still inactivated and potassium conductance is still elevated. The same current therefore starts a new spike ahead of the impulse and leaves the membrane behind it silent."),
("In this way, refractoriness sets the **direction** of conduction.",
 "Each impulse leaves a stretch of refractory membrane in its wake, so a spike started at one end of a fiber travels to the other end as a single event. An axon stimulated in the middle sends impulses both ways. In the intact animal, impulses usually start at one end, such as a sensory ending, so they travel in one direction."),
("Refractoriness also caps how often an axon can fire.",
 "Before the next spike can begin, sodium availability has to recover. Since every impulse in a fiber has nearly the same size, stimulus strength is carried by the number and timing of impulses. A stronger input therefore produces more impulses, closer together, up to the rate that refractoriness allows."),
]

S[34] = [
("Returning to the whole animal, songbirds offer a clear case of **vocal learning**, the modification of vocal output through experience with sounds.",
 "Zebra finch males learn their song from an adult male tutor. To measure what the tutor contributes, Fehér and colleagues separated young males from adult song early in development. They then compared the resulting **isolate songs** with species-typical songs recorded in established colonies."),
("Normal zebra finch song is built from **motifs**, repeated sequences of distinct syllables.",
 "Tutored males repeated the same motif several times in a row. Isolate songs, by contrast, contained prolonged or stuttered units with less regular timing. **Spectrograms**, records of sound frequency over time, captured these differences on a 200 ms scale over frequencies up to 8 kHz."),
("The difference reflects the tutor's role as a **developmental input** that shapes song over weeks.",
 "Hearing a tutor gives the young bird a model that it memorizes and later uses to guide its own practice. Isolate males keep the full capacity to sing and build their songs with the same vocal system. The tutor's song therefore determines the form that this capacity produces."),
]

S[35] = [
("To describe isolate song precisely, Fehér and colleagues treated it as a **behavioral phenotype**, a measurable form of behavior.",
 "They measured song at three timescales: **spectral features** over 10 ms, the persistence of acoustic structure over 10 to 100 ms, and **rhythm** over 200 to 1,000 ms. Each timescale captures a different level of song organization. Measuring all three allows each level to be compared separately."),
("At every timescale, isolate songs differed from wild-type songs.",
 "Within sounds, they had lower **frequency modulation**, the change in pitch over time. Across sounds, they had longer **acoustic states**, stretches in which successive spectral patterns stay similar. At the largest timescale, their rhythm was less organized than the rhythm of wild-type song."),
("To make these comparisons, the authors described song with **feature distributions** across many renditions.",
 "Each bird's song was summarized by the full range of values for each feature, instead of by one preferred example. Distributions from isolates and wild-type birds could then be compared feature by feature. The same method later allowed each feature to be tracked separately as song changed across generations of learners."),
]

S[36] = [
("The first of those changes came from **biased imitation**, copying that changes a feature in a consistent direction.",
 "To look for it, Fehér and colleagues paired juvenile males with adult isolate tutors. Each tutor and pupil lived together in a sound-isolated chamber. Throughout the tutoring period, the researchers checked that each tutor's song stayed stable."),
("Under these conditions, pupils shortened unusually long tutor syllables.",
 "One tutor syllable averaging 367 ms, for example, was copied with an average duration of 243 ms. Across many tutor and pupil pairs, syllables shorter than about 230 ms were copied close to their original duration. Longer syllables, by contrast, were consistently shortened."),
("The pupils therefore took their syllables from the tutor and edited them as they learned.",
 "Each pupil reproduced the tutor's syllable material, so the tutor remained the source of the song. The edits followed a rule, cutting long syllables toward the normal range. Because of this built-in edit, the pupil's song ended up closer to wild-type song than the tutor's."),
]

S[37] = [
("Pupils edited **syllable abundance** in the same way, changing the share of the song occupied by one syllable type.",
 "Many isolate tutors sang songs dominated by a single repeated syllable. Fehér and colleagues measured how often that syllable appeared in the songs their pupils learned. They then compared its abundance in the tutor song with its abundance in the pupil song."),
("In pupil song, the dominant syllable fell to about 20 to 30% of the song.",
 "The pupils kept the tutor's syllable but sang it less often. At the same time, they arranged their syllables into more structured motifs. Their learned songs thus became more balanced in syllable use than the songs of their tutors."),
("This result separates the identity of a learned sound from its frequency of use.",
 "A pupil can copy the sound of a syllable closely while changing how often it sings it. Both duration and abundance were edited in the direction of wild-type song. As a result, pupils of isolate tutors built more typical song from abnormal material, so species-typical structure can emerge without a normal model."),
]

S[38] = [
("These edits matter because imperfect copying can change a song in two different ways.",
 "**Random error** scatters copies around the model in no particular direction, so over generations a song drifts. A **copying bias**, in contrast, alters copies in a consistent direction. Over repeated learning, a bias moves song toward the range that the bias favors."),
("Fehér and colleagues found the second kind, a copying bias.",
 "Pupils matched tutor syllable durations within roughly the wild-type range, whose middle half spans about 67 to 180 ms, and shortened longer syllables. Abundance followed the same rule, copied when typical and reduced when one syllable dominated. Instead of pupils scattering around perfect copies, the whole tutor and pupil relationship shifted."),
("Since the bias acts on atypical features and spares typical ones, its effect shrinks as song improves.",
 "Large deviations are corrected strongly and small ones weakly. The largest change therefore comes in the first generation, with smaller changes in later generations. In wild colonies, the same bias keeps song within species-typical bounds despite copying errors in every generation."),
]

S[39] = [
("To follow the bias across generations, Fehér and colleagues built song lineages, each step of which is a **tutoring generation**.",
 "In one tutoring generation, a learner acquires song and later serves as the model for another learner. The lineages started from isolate founders. Each pupil became a tutor when it reached adulthood at about 120 to 140 days, and the following pupil learned from it in the same controlled setting."),
("Along these lineages, song moved toward the wild-type distribution over three to four learning generations.",
 "Sustained acoustic states became shorter from one generation to the following one. Spectral and rhythmic features also became more typical. Because each learner started from the altered song of its own tutor, the changes accumulated along the lineage."),
("This accumulation is **cultural transmission**, the passage of behavior through social learning.",
 "Tutors and pupils in a lineage could be genetically unrelated, so the change traveled through learning instead of genes. Three to four generations were enough to rebuild species-typical song from an isolate starting point. Culture in zebra finches therefore restores song structure within a few generations."),
]

S[40] = [
("The same process also unfolded in a social group, an acoustically isolated **colony** founded with an isolate male and females.",
 "Normal adult song was absent from this colony from the start. New males hatched in the colony learned from the birds around them. Over two years, the researchers recorded the songs of successive clutches."),
("Across those clutches, colony songs moved toward wild-type characteristics.",
 "This change paralleled the change seen in the controlled tutor and pupil lineages. **Rhythm** approached the normal pattern especially quickly in the colony. Other features changed more gradually across successive generations of learners."),
("Colony life adds several social routes for shaping song.",
 "Young males in the colony could hear many potential tutors and choose among them. Females could respond to male song, and males competed with one another. Even with all of these social factors present, the colony converged on the same wild-type endpoint as the one-to-one lineages."),
]

S[41] = [
("Taken as a whole, the lineage and colony results show that isolate song is the output of an inherited **learning system** that received no model.",
 "The genome supplies copying biases and a range of acceptable features. Species-typical song appears when those biases act repeatedly on song material. The pupils' systematic edits reveal this inherited rule, since they appear even when the available model is abnormal."),
("For this reason, Fehér and colleagues call wild-type song a **multigenerational phenotype**.",
 "Such a phenotype is partly encoded in the founders' genes and partly in the social environment. It needs several learning generations to be fully expressed. Because pupils were unrelated to their tutors, learning carried the change along the lineage, while biases shared by all the birds set its endpoint."),
("Ontogeny, then, can extend beyond one lifetime.",
 "Birds with the same inherited predispositions sing isolate song in one generation and near wild-type song a few generations later. The development of one bird's song depends on what its tutor learned, which depended on the tutor's own tutor. Building on this, the authors propose testing whether gene expression and neuronal reorganization in the song system also change in an orderly way across such generations."),
]

S[42] = [
("The molecular side of song learning can be tested with **RNA interference**, which reduces the expression of a target gene.",
 "In this method, short RNA sequences guide the cell's machinery to suppress the target's **messenger RNA**, the template used to make protein. Haesler and colleagues delivered a **short hairpin RNA** against FoxP2 using a **lentiviral vector**. The vector's job is to carry this experimental construct into cells."),
("They placed the knockdown in Area X before tutoring began.",
 "Injections were made on day 23 after hatching, and each pupil lived with a tutor from day 30. Along with the hairpin, the virus carried a **reporter** gene that made infected cells fluorescent. Reporter fluorescence therefore marked the infected region, while the hairpin reduced FoxP2 in those same cells."),
("This design tests a molecular cause of developmental learning.",
 "The researchers changed one gene in one nucleus at a chosen age and then measured adult song. Adult songs of knockdown birds were compared with songs of birds that received control constructs. Any difference between these groups identifies FoxP2 in Area X as a contributor to how song is learned."),
]

S[43] = [
("For that conclusion to hold, the knockdown needed **specificity**, meaning that it acts on its intended target.",
 "Haesler and colleagues therefore designed two different hairpin RNAs, each directed at a different part of the FoxP2 sequence. They also made a **nontargeting** hairpin that matches no finch gene. Two independent hairpins against one gene check that any effect comes from the target itself."),
("In cultured cells, both FoxP2 hairpins reduced FoxP2 protein.",
 "FoxP1, the closest relative of FoxP2, stayed comparatively unaffected. The protein measurements also included **actin** as a loading control. Equal actin bands confirm that each sample contained the same amount of material, so a weaker FoxP2 band reflects less FoxP2."),
("Reducing FoxP2 matters because it is a **transcription factor** that controls the expression of many downstream genes.",
 "FoxP2 binds DNA and regulates the transcription of other genes. Lowering its level therefore changes the activity of a whole set of genes in the affected neurons. The knockdown thus tests the role of this regulatory protein in song learning."),
]

S[44] = [
("A further requirement was to confirm the **knockdown** in the brain, since a knockdown is a partial reduction of gene expression, distinct from deletion of the gene.",
 "Haesler and colleagues measured FoxP2 RNA and protein in Area X after viral delivery. For tissue comparisons, they used a control injection in the opposite hemisphere. That hemisphere supplied a matched comparison within the same brain."),
("In the infected region, FoxP2 messenger RNA fell by about 70%.",
 "This measurement was made at day 50 after hatching, in the middle of song learning. **Immunofluorescence**, labeling of a protein with fluorescent antibodies, also revealed weaker FoxP2 staining in targeted tissue. The reduction seen in cultured cells therefore also occurred in the living brain."),
("The infected volume covered about one fifth of Area X.",
 "Within that portion of the nucleus, the knockdown reduced FoxP2. Reporter labeling located the infected cells, and FoxP2 labeling measured the protein in the same tissue. A partial reduction in a fraction of Area X was therefore enough to change how the birds learned song."),
]

S[45] = [
("Because RNA interference could alter song through effects unrelated to FoxP2, each possible side effect needed its own control.",
 "The possible side effects include viral infection, activation of the cell's silencing machinery, injection damage and neuron loss. To address silencing, the **shGFP** hairpin targets the fluorescent reporter, a protein from jellyfish, instead of a finch gene. It engages RNA silencing while leaving every native protein intact."),
("The remaining controls addressed infection and cell loss.",
 "The nontargeting hairpin controls for infection and for expressing a foreign hairpin. Across groups, the infected volume was similar, and staining revealed no added cell death and no change in neuron density. Most infected cells were neurons, the cell type that expresses FoxP2 in this nucleus."),
("A comparison with lesions then separated knockdown from damage.",
 "Birds with juvenile Area X lesions sing unusually long syllables in an inconsistent order. Knockdown birds instead omitted syllables and copied others imprecisely. This distinct phenotype indicates that reduced FoxP2 changes how surviving neurons work, which differs from the effect of damage."),
]

S[46] = [
("With these controls in place, the first outcome Haesler and colleagues measured was **imitation completeness**, how much of the tutor's song appears in the pupil's song.",
 "They compared adult songs after FoxP2 knockdown with songs of two control groups, one given the nontargeting hairpin and one given the shGFP hairpin. For each pupil, a **similarity score** summarized how much tutor material it matched. Higher scores therefore mean more of the tutor's song was copied."),
("Knockdown pupils omitted tutor syllables or copied them imprecisely.",
 "Some pupils from different treatment groups shared the same tutor. For these pupils, mean similarity scores were about 62 for knockdown birds and 83 for controls. Because the tutors were the same across groups, the difference traces to the treatment instead of the tutor."),
("The knockdown birds sang complete songs that left out parts of the tutor model.",
 "The syllables they did sing were recognizable copies of tutor syllables. The missing syllables mark material that the bird heard during tutoring and never incorporated into its own song. Completeness therefore measures how fully a young bird acquires its model."),
]

S[47] = [
("A second outcome, **imitation accuracy**, measures how precisely a pupil's syllable matches the tutor's syllable.",
 "Accuracy applies to syllables the pupil has copied, whereas completeness asks which syllables were copied at all. Haesler and colleagues scored the two separately. Scoring them separately divides learning into acquiring a syllable and reproducing it well."),
("For pupils sharing the same tutors, accuracy scores were about 72 after knockdown and 74 in controls.",
 "This gap was smaller than the gap in completeness between the groups. Even so, syllable duration diverged more from the tutor in knockdown birds. The acoustic structure of their syllables also differed more from the model."),
("To capture acoustic structure, the paper measured **acoustic entropy**.",
 "Entropy describes the spectral noisiness of a sound, from pure tones to broadband noise. It measures the structure within a syllable, independent of how many syllables were learned. The changes in entropy and duration reveal that knockdown altered the fine structure of copied syllables as well as which syllables were copied."),
]

S[48] = [
("A third outcome was **performance variability**, the variation among repeated productions of the same action.",
 "For song, each production is a **rendition**, one performance of a syllable. Haesler and colleagues compared many renditions of the same syllable within each adult bird. This within-bird variability differs from accuracy, which compares the bird with its tutor."),
("Knockdown birds sang less consistent syllables.",
 "From one rendition to the following one, their syllables varied more in acoustic form. Their syllable durations were also more variable. Control birds, by contrast, produced highly stereotyped renditions, as adult zebra finches normally do."),
("Stable adult song thus depends on FoxP2 in Area X during development.",
 "Knockdown pupils acquired recognizable syllables, and their performance stayed inconsistent into adulthood. In normal birds, song stabilizes, or **crystallizes**, near day 90 after hatching. Reduced FoxP2 during learning left adult song more variable than normal crystallized song."),
]

S[49] = [
("To find out when these deficits arise, Haesler and colleagues followed each bird's **developmental trajectory**, the change in a phenotype through time.",
 "They recorded songs at days 65, 80 and 90 after hatching. Measuring several ages reveals when a deficit appears and how it changes. At each age, they tracked both imitation accuracy and variability."),
("These recordings revealed that knockdown pupils fell behind early and stopped improving.",
 "By day 65, they were already less accurate than controls. After day 80, control birds kept improving, whereas knockdown birds stayed at the same level. The gap between the groups therefore widened late in learning."),
("Variability followed a different time course from accuracy.",
 "At day 65, variability was similar in knockdown and control birds. Toward adulthood, it increased in knockdown birds. From this sequence, the authors proposed that knockdown impairs the adjustment of song toward the memorized tutor model."),
]

S[50] = [
("That adjustment happens within the two overlapping phases of song learning.",
 "In the **sensory phase**, from about day 25, a young male memorizes the tutor song. In the **sensorimotor phase**, he practices, moving from quiet **subsong** through **plastic song**. Throughout this practice, he matches his own song to the memorized model until it stabilizes near day 90."),
("A **reinforcement** account explains the matching: variable renditions are produced, and the closest matches to the model are strengthened.",
 "Area X has the inputs this account requires. Its FoxP2-expressing **spiny neurons** receive glutamate input from the song nucleus **HVC**, which is active during singing, and **dopamine** input from the midbrain, a candidate reinforcement signal. Area X therefore receives a signal about the song being sung and a signal that could report whether a rendition was better or worse than expected."),
("For reinforcement to work, the bird must hear its own voice.",
 "It compares its practice songs with the memorized tutor song through **auditory feedback**, and deafening juveniles or disrupting their feedback produces abnormal song. The FoxP2 knockdown phenotype overlaps with these feedback deficits. On this basis, the authors place the deficit in auditory-guided motor learning."),
]

S[51] = [
("Internal state also shapes behavior, through **motivation**, a state-dependent readiness to perform an action that is measured through behavior.",
 "Poláček and colleagues studied it in tree sparrows, *Passer montanus*, during egg laying and during incubation. They placed flat cardboard objects in nests and recorded whether and when the birds removed them. Removal behavior then served as the measure of the birds' readiness to clear objects from the nest."),
("To find out which features matter, the objects varied one feature at a time around a standard egg-shaped model.",
 "The standard model was about 19.4 mm long, matching a normal egg. Other objects differed from it in size, color or shape. Most objects were removed within the 60 minute observation period, and the timing depended on both the object and the breeding stage."),
("Using flat objects made removal physically easy.",
 "A real egg is rounded and smooth, so the bird must grasp it or puncture its shell to remove it. A flat piece of cardboard, by contrast, can be picked up and carried with little difficulty. Lowering this motor demand allowed the experiment to measure which object features prompt removal."),
]

S[52] = [
("Object size revealed **state dependence**, in which the effect of a stimulus changes with the animal's condition.",
 "Poláček and colleagues presented tree sparrows with flat egg-like objects about 15.0, 19.4 or 23.3 mm long. Apart from size, the objects matched in material and general appearance. Removal was recorded through a 60 minute observation period."),
("During egg laying, larger objects were removed faster.",
 "Normal-sized objects were removed at intermediate speed, and small objects most slowly. During incubation, this size ordering largely disappeared. The same objects therefore produced different responses at different breeding stages."),
("These speeds were measured as **latency**, the time between a defined event and the response.",
 "Here, latency ran from the bird's first entry into the nest until it emerged carrying the object. The published curves track how many objects remained in nests over time. Because breeding stage changed how strongly size affected latency, the results reveal an interaction between stimulus features and internal state."),
]

S[53] = [
("Color tested **stimulus discrimination**, responding differently to stimuli that differ in one property.",
 "Poláček and colleagues compared flat white, normal-colored and dark egg-shaped objects. All three matched the standard model in size. The feature that varied was **lightness**, how light or dark an object appears."),
("White objects were removed faster than dark objects.",
 "This difference held over the 60 minute observation period. To test egg recognition, the researchers also compared each object's lightness with the lightness of the bird's own clutch. Removal speed followed the object's own lightness, independent of how closely it matched the bird's eggs."),
("The authors therefore linked fast removal of pale objects to **nest sanitation**, the removal of unwanted material from a nest.",
 "During nesting, parents remove eggshell fragments and nestling **faecal sacs**, which are pale. White objects resemble this waste material. The fast response to white objects therefore matches a cleaning task."),
]

S[54] = [
("Nest sanitation also suggested an **adaptive explanation** for egg removal, one that attributes a trait's evolution to consequences that favored it.",
 "**Brood parasites** lay their eggs in other birds' nests, and hosts that remove those eggs avoid raising the parasite's young. Poláček and colleagues asked whether nest sanitation could be the evolutionary background for this removal. A cleaning behavior that already removes foreign objects could have been refined into a defense against parasite eggs."),
("To test the role of shape, they compared square and egg-shaped objects, which were removed at similar speeds.",
 "The two shapes matched in surface area and color, and removal was followed for 60 minutes. Shape produced no clear overall difference in removal latency. The birds therefore treated both shapes as foreign material to be cleared."),
("When real eggs were added to nests, the birds usually incubated them instead of ejecting them.",
 "The general tendency to remove foreign objects was strong, while specific removal of egg-shaped objects was weak. This pattern fits a removal behavior rooted in nest cleaning. On that basis, the authors propose nest sanitation as the ancestral precursor of egg rejection."),
]

S[55] = [
("Keeping a real egg can have three different causes: the bird may have missed it, lacked the motivation to remove it, or been physically unable to remove it.",
 "All three causes end in the same outcome, an egg left in the nest. Counting ejections of real eggs therefore records the outcome without its cause. Comparing real eggs with easily carried objects isolates the motor step."),
("That comparison produced a large gap: tree sparrows ejected real added eggs in 2 of 19 cases but removed 81.7% of flat objects within an hour.",
 "Removal was common when the object was easy to carry and rare for a real egg. From this gap, the authors identify the difficulty of grasping a rounded egg as a major barrier to ejection. The birds were ready to clear their nests, and the physical act of removal was the main obstacle."),
("Breeding stage and sex also changed removal.",
 "Size affected removal mainly during laying, when a parasitic egg could still hatch alongside the host's own clutch. White objects went fastest during incubation, the stage when parents clean the nest. Across stages, females removed objects in 21 of 22 opportunities and males in 4 of 11, so females did most of the removal."),
]

S[56] = [
("Back in the moths, sound production depends on an **effector**, a structure that produces an action.",
 "Barber and colleagues set out to identify the structures moths use to make ultrasound. They combined recordings of the sounds with anatomical inspection of the body. They then manipulated candidate structures to test which ones produce sound."),
("In *Mittonia hampsoni*, the effector is a set of modified scales on the **tegula**.",
 "The tegula is a small structure at the base of the forewing, and its modified scales take part in **percussive** sound production with each wingbeat. **Ablation**, removing or disabling the scales, confirmed their role. Once the scales were disabled, their contribution to the sound was lost."),
("Other moths make similar sounds with different effectors.",
 "Some species rub modified scales together, while others buckle stiff cuticular plates called **tymbals**. These distinct structures produce sounds that serve similar anti-bat functions. Similar acoustic behavior has therefore evolved repeatedly from different body parts, matching the multiple origins of moth ultrasound."),
]

S[57] = [
("One function of these sounds is **aposematism**, signaling that warns a predator that prey is defended.",
 "To test for it, Barber and colleagues measured the anti-bat sounds of 33 Ecuadorian moth species. A **dimensionality-reduction** method summarized the many acoustic measurements in a few coordinates. Grouping similar sounds in these coordinates produced five acoustic clusters."),
("Each cluster contained at least one genus that bats found unpalatable.",
 "Most clusters also contained moths that bats readily ate. Defended and undefended moths therefore shared similar sounds. This mixture fits a community of acoustic warning signals and their mimics."),
("Warning signals of this kind work through **predator learning**.",
 "A bat that attacks a defended moth and gets a bad meal learns to pair the sound with that outcome. Afterward, the sound by itself can stop an attack. Every moth in a cluster then gains protection from each bat that has learned the shared sound."),
]

S[58] = [
("Within these clusters, a warning sound is **honest** when the prey is defended and a **bluff** when a palatable moth copies the warning of a defended one.",
 "In **Batesian mimicry**, a palatable mimic exploits bats' learned avoidance of a defended model. In **Müllerian mimicry**, defended species share one signal, so a bat learns one lesson that protects all of them. A Batesian mimic is therefore a cost to its model, while Müllerian co-mimics share the cost of educating predators."),
("Telling honest signals from bluffs requires knowing how bats treat each moth, so Barber and colleagues tested palatability with the sound-producing structures disabled.",
 "With the clicks silenced, a bat's rejection reflected the moth's taste. A trial counted when the bat ate a known palatable moth both before and after the test moth, confirming that the bat was hungry. Partly eaten moths received intermediate scores, with head, thorax and abdomen weighted differently."),
("These palatability results assign moths to candidate mimicry roles.",
 "Palatable calpines and sphingids shared a cluster with an unpalatable dalcerid, a candidate **Batesian** group. Geometrids grouped with a tiger moth, a candidate **Müllerian** group. Mimicry in this moth community therefore spans both forms, with sound as the shared warning signal."),
]

S[59] = [
("A third proposed function, sonar jamming, was identified through **duty cycle**, the fraction of an interval occupied by sound.",
 "Earlier bat and moth studies found that sounds with a duty cycle above about 18% can interfere with a bat's sonar. Barber and colleagues applied this criterion to the sounds they recorded. Lineages above the criterion became candidates for jamming."),
("**Sonar jamming** disrupts the bat's processing of its returning echoes.",
 "Dense clicks arriving during an attack interfere with the bat's processing of echoes from the moth. Using the duty-cycle criterion, the mapping indicated independent origins of possible jamming in at least six subfamilies. Jamming therefore joins warning and mimicry as a third proposed function of moth ultrasound."),
("To deploy a jamming sound, a moth needs an ear.",
 "One high-duty-cycle group lacked ears, so these moths have no in-flight cue that a bat is approaching and no way to time their sound to an attack. Jamming protects a moth in flight when detection, sound production and timing are all present. Detection by the ear is therefore the first step in every acoustic defense of moths."),
]

TAKEAWAYS = [
("Four questions organize the study of behavior.", "Causation, ontogeny, survival value and evolution each call for their own evidence, and a full account of a behavior answers all four."),
("Proximate causes include development.", "Sensory cues and membrane mechanisms act in the moment, and experience builds the machinery over weeks, so both explain how a behavior comes about within the animal."),
("Ultimate explanations combine consequences and history.", "Palatability tests reveal what moth sounds do today, and phylogenies reveal when and how often those sounds arose."),
("Targeted manipulations identify causes.", "Cue shifts, reversals, masking, molecular controls and shared tutors each change one candidate cause while holding the rest fixed."),
("Neural mechanisms span levels.", "Ionic conductances generate the spike, FoxP2 in Area X shapes song learning, and visual scene matching guides the wasp home."),
("Learning and inheritance interact.", "Inherited copying biases act on tutor song in every generation, so cultural transmission rebuilds species-typical song."),
]

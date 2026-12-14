# Lecture 1 scaffolded rewrite: every content slide = 3 groups of (lead sentence, supporting sentences).
# **bold** marks key terms, *italic* marks species names. TITLES holds slide titles that change.

TITLES = {
    21: "Behavior is analyzed at several levels",
    53: "Pale objects are removed fastest",
    54: "Nest sanitation as the origin of egg removal",
    55: "Egg removal depends on the ability to grasp",
    59: "Duty cycle identifies candidate sonar jammers",
}

S = {}

S[2] = [
("**Neuroethology** studies how nervous systems produce the behaviors animals use to solve natural tasks.",
 "The solitary digger wasp *Microbembex monodonta* carries food back to a nest whose entrance it has buried under sand. Each return requires the wasp to land on one precise spot in open sand. Cormons and Zeil used this task to find out which senses guide the final approach to the nest."),
("A **transparent cover** keeps the scene visible while blocking smell, touch and other local cues at the nest.",
 "Cormons and Zeil placed clear covers over nests, including a sealed tray 5.9 × 5.9 cm wide. Returning wasps landed on the cover and tried to dig directly above the hidden entrance. Accurate search over a sealed surface placed the guiding information in what the wasp sees."),
("A **behavior** is an observable action, and its sensory causes can be tested in the intact animal.",
 "Digging marks the place where the wasp expects its nest, so the position of each attempt measures where the animal places its goal. Changing what the wasp can sense and recording where it digs ties a sensory input to a specific action. This behavioral analysis identifies the sensory system that a neural study of nest finding has to examine."),
]

S[3] = [
("In 1963, Tinbergen organized the study of behavior around **four questions**.",
 "**Causation** asks which processes produce a behavior, and **ontogeny** asks how it develops within an individual. **Survival value** asks how the behavior affects survival, and **evolution** asks how it arose across lineages. Each question calls for its own kind of evidence, and a complete account of a behavior answers all four."),
("Barber and colleagues applied two of these questions to **anti-bat ultrasound** in moths.",
 "They played recorded bat calls to moths and noted which species answered with ultrasonic sound. They then mapped sound production onto a **molecular phylogeny**, a tree of relationships built from genetic data. Anti-bat sounds appeared in 52 of 252 tested genera, scattered across many branches of the tree."),
("The playback test and the phylogeny answer different questions about the same behavior.",
 "Playback addresses causation, because a bat call is a stimulus that triggers sound production in the moment. The phylogeny addresses evolution, because the spread of the trait across related groups records its history. Tinbergen argued that ethology gains its strength from integrating these questions within one study system, as the moth work does."),
]

S[4] = [
("**Causation**, or mechanism, concerns the events inside and around an animal that produce an action.",
 "Cormons and Zeil trained returning wasps with three cork landmarks placed around a hidden nest. While the wasps were away, the experimenters shifted the whole cork arrangement by 3.4 to 6.75 cm. The real burrow stayed where it was, so the landmarks and the goal now pointed to different places."),
("On return, the wasps began digging where the shifted corks placed the nest.",
 "Their first attempts landed beside the moved landmarks, away from the true entrance. The wasps then corrected their search and entered the burrow. Moving a visual cue moved the start of the search, which identifies the cue as a cause of where digging begins."),
("A **cue** is information an animal uses to guide a behavior.",
 "A displacement test moves one cue while the goal stays fixed, so any shift in behavior follows the cue. This design isolates the cause of a response within the intact animal. In the wasp, nearby objects around the nest entrance serve as cues that set the location of the first dig."),
]

S[5] = [
("**Ontogeny** is the development of an individual's behavior and of the machinery that produces it.",
 "Fehér and colleagues raised male zebra finches, *Taeniopygia guttata*, without access to adult male song. The birds lived in sound-isolated chambers from day 30 to day 120 after hatching, the period when young males normally learn from an adult tutor. Their adult songs were then compared with songs recorded in established colonies."),
("Song-deprived males produced **isolate song**, a distinct adult song form.",
 "Their syllables were often prolonged or stuttered, and the order of syllables was less regular than in colony song. Each bird still developed a full song, so singing itself emerged without a tutor. Experience with an adult model shaped the form the song took."),
("A **syllable** is a recurring acoustic unit of birdsong.",
 "In normal development, a young male hears adult song, stores a memory of it, and gradually shapes his own syllables to match. Isolation removes the model during that learning period while leaving the bird's vocal system intact. Isolate song therefore reveals what the developing song system produces when it receives no model to copy."),
]

S[6] = [
("**Survival value**, often called biological function, concerns how a behavior affects survival and reproduction.",
 "Barber and colleagues played bat echolocation calls to moths and recorded the ultrasound the moths produced in reply. They measured the acoustic properties of each response. They also offered moths to bats to find out which species bats would eat."),
("The moth emissions were centered near **65 kHz**, within the **ultrasonic** range that bats use and hear.",
 "Ultrasound is sound above the frequency range humans can hear. Some sound-producing moths were **unpalatable**, meaning bats rejected them as food, while others were readily eaten. Palatability matters for function, because a warning sound protects best when a real defense stands behind it."),
("Function is assessed by measuring the consequences of a behavior for the animal.",
 "For an unpalatable moth, a sound that bats learn to pair with a bad meal can stop an attack before it reaches the moth. For a palatable moth, a similar sound gains protection by resembling the sound of a defended species. Barber and colleagues used the palatability tests to match each sound with one of these candidate defensive functions."),
]

S[7] = [
("**Evolutionary history** concerns how a trait originated and changed across generations and lineages.",
 "Barber and colleagues placed their playback results on a phylogeny of **Lepidoptera**, the order of moths and butterflies. A **lineage** is a line of ancestral and descendant populations. Mapping sound production onto the tree reveals where the trait appears among related groups."),
("Anti-bat ultrasound turned out to be widespread across moths.",
 "Sound production appeared on many separate branches instead of in one familiar group. The authors inferred that it arose multiple times independently. They also found evidence of possible **sonar jamming** in at least six subfamilies, using **duty cycle**, the fraction of time filled with sound, as the acoustic indicator."),
("**Convergent evolution** produces similar traits in separate lineages.",
 "When many unrelated moth groups make similar anti-bat sounds, bat predation has repeatedly favored the same defensive solution. Historical reconstruction combines traits measured in living species with their genetic relationships. This comparative method answers Tinbergen's evolution question for behaviors that leave no fossils."),
]

S[8] = [
("A moth answers a bat after its **ears** detect the bat's sonar.",
 "Barber and colleagues report ears in about 85% of Macroheterocera species. The hearing organs sit on different body regions across the order, and in hawkmoths they are on the mouthparts. The authors propose that moth ears first served as general monitors of environmental sound and were later **co-opted**, or recruited to a new use, for detecting bat cries."),
("The ear's present use and its origin answer two different Tinbergen questions.",
 "Detecting bats is the current survival value of the ear, measured in living moths. The origin of the ear is inferred from how ears are distributed across lineages. An organ that evolved for one use and now serves another is a clear case of the split between survival value and evolution."),
("The receiver's hearing shapes the signal.",
 "Moth clicks centered near 65 kHz fall within the band where most bats hear best. Three subfamilies clicked when handled. Bats often strike prey with a wing or tail membrane and pass it to the mouth before biting, so a click made at contact can still change the outcome of a capture."),
]

S[9] = [
("**Proximate explanations** describe how a behavior is produced and how its machinery develops.",
 "Haesler and colleagues reduced the expression of **FoxP2**, a **transcription factor** that regulates the expression of other genes. They targeted zebra finch **Area X**, a basal ganglia nucleus involved in song learning. A **nucleus** is a defined group of neurons within the brain."),
("The manipulation was timed to precede song learning.",
 "Viral injections into Area X were made on day 23 after hatching, and each bird lived with a tutor from day 30. As adults, the knockdown birds copied their tutors' songs less completely and less accurately than control birds. A molecular change in one nucleus during development altered vocal behavior weeks later."),
("Development is part of the proximate account of behavior.",
 "Tinbergen's causation and ontogeny questions both ask how a behavior comes about within the animal, on short and long timescales. The FoxP2 experiment spans both timescales, because a gene acting in juvenile Area X shapes the song an adult produces. Causation and ontogeny form the **proximate** half of Tinbergen's framework, and survival value and evolution form the **ultimate** half."),
]

S[10] = [
("**Ultimate explanations** address the consequences of a behavior and its evolutionary history.",
 "Barber and colleagues recorded the anti-bat sounds of a moth community in Ecuador. They grouped the sounds by acoustic similarity and found five clusters. Several clusters contained both palatable and unpalatable moths."),
("**Mimicry** is resemblance between the signals of different organisms that changes how a receiver responds.",
 "A palatable moth whose sound resembles that of a defended species benefits from bats' learned avoidance of the defended one. Clusters that mix palatable and unpalatable moths fit this pattern. Under the mimicry account, a bat that learns to avoid one sound avoids every moth producing a similar sound."),
("A signal's present function and its origin are separate parts of an ultimate explanation.",
 "A sound can arise for one reason and later gain a new function, as moth ears did. Several lineages can also converge on similar sounds because bats favor the same signal in each. Explaining the moth community combines tests of bat behavior, which reveal present function, with phylogenetic reconstruction, which reveals origins."),
]

S[11] = [
("Tinbergen traced ethology to **comparative studies** of behavior.",
 "His 1963 account named Whitman (1898, 1919), Heinroth (1911), Huxley (1914, 1923) and Lorenz (1937) as founders of the field. These workers described behavior patterns carefully and compared them across related species. Tinbergen defined ethology as the biological study of behavior, a field broader than the study of innate acts."),
("Tinbergen described ethology as moving from **description** toward **experimental analysis**.",
 "Careful observation of natural behavior comes first, because it defines the behavior and the context in which it occurs. Experiments then test which factors cause it. Tinbergen's own field work on digger wasps followed this sequence, observing nest returns and then moving objects around the nest."),
("Cormons and Zeil applied the same approach to *Microbembex monodonta*.",
 "Their experiments used three kinds of manipulation: moving landmarks, blocking the distant view with a barrier, and covering the nest to mask smell and touch. Each manipulation changes one source of information while the nest stays in place. The 2023 paper ties these experiments directly to Tinbergen's earlier landmark studies."),
]

S[12] = [
("An **operational definition** states exactly how a behavior is measured.",
 "Cormons and Zeil defined the location of search as the position of visible digging attempts. Each attempt leaves a mark in the sand, so a returning wasp leaves a physical record of where it searched. The positions of these marks were measured relative to the true burrow."),
("Recording position turns a field observation into numbers.",
 "The apparatus included centimeter grids, so every digging attempt could be placed on a map around the hidden goal. Repeated attempts in each condition gave a distribution of search positions. The center of that distribution measures where the wasp expects the nest, and its spread measures how precisely it searches."),
("An **ethogram** is a systematic catalog of an animal's behavioral repertoire.",
 "Classical ethology began with ethograms that describe the full set of actions a species performs. A focused study selects one action from the repertoire, such as digging at the nest, and defines its measurable features. Choosing an action that marks the animal's goal gives the wasp experiments a precise readout of navigation."),
]

S[13] = [
("A **landmark** is a feature of the surroundings that provides positional information.",
 "Cormons and Zeil placed cork stoppers 3.5 cm high around wasp nests. The wasps left and returned several times with the corks in place, which gave them the chance to learn the arrangement. The experimenters then shifted the cork arrangement as a unit."),
("Returning wasps first dug where the nest should be relative to the moved corks.",
 "The digging marks shifted with the landmarks, away from the unchanged burrow. The wasps then often flew around the misleading arrangement for two to three minutes. After this search flight they corrected their position and found the real entrance."),
("The sequence of responses reveals two sources of guidance.",
 "The first dig follows the local landmarks, which dominate the wasp's estimate at the moment of arrival. The later correction follows other information in the scene that the shift left unchanged. Recording the first attempt separately from final success exposes the **cue conflict**, the competition between information sources that now point to different places."),
]

S[14] = [
("The **snapshot model** proposes that an insect stores a view of the scene seen from its goal.",
 "On return, the insect moves so as to shrink the mismatch between the stored view and its current view. Image difference grows steadily with distance from the goal. Reducing it step by step therefore leads the insect to the spot where the two views agree."),
("Shifting the corks moves the place where the nearby part of the scene matches.",
 "Close to the nest, nearby objects sweep across the eye faster than distant ones as the wasp moves, so they strongly control where the match is best. The stored view is **relational**: it specifies where the entrance lies relative to visible objects. It contains no image of the entrance itself, which the wasp had buried under sand."),
("The same model predicts the later correction.",
 "The distant scene stayed in place when the corks moved. After the first dig misses, the remaining mismatch in the wider panorama points back to the true entrance. Cormons and Zeil also noted that wasps searching in front of their burrows tend to stop slightly short of the goal, which may protect against overshooting it."),
]

S[15] = [
("The **visual panorama** is the broad scene that surrounds an animal.",
 "Cormons and Zeil first trained wasps with a local arrangement of cubes around the nest. They then set up an opaque barrier 100 × 60 cm in size, 50 cm behind the nest. The barrier blocked much of the distant scene that the wasp sees as it approaches."),
("Without the barrier, the wasps followed the shifted cubes.",
 "With the barrier present, the same wasps neither dug nor hovered at the center of the cube arrangement. The cubes remained fully visible, and the wasps still reached the area around the nest. Blocking the distant view abolished the wasps' use of the nearby landmarks."),
("**Context** controls the use of a cue.",
 "A change in the surroundings altered how the wasp responded to landmarks that were themselves unchanged. The local cubes guided search when the panorama in which they had been learned was intact. Nearby and distant features therefore form parts of one remembered scene."),
]

S[16] = [
("A **reversal test** restores an earlier condition and checks whether the earlier behavior returns.",
 "In the cube and barrier experiment, wasps first followed the shifted cubes with the distant view intact. When the barrier blocked that view, they stopped following the cubes. The experimenters then removed the barrier and recorded the next returns."),
("Landmark use returned as soon as the panorama was restored.",
 "Eight wasps followed the cubes after the first shift, none followed them with the barrier present, and nine followed them after the barrier was removed. A wasp counted as following when it dug or hovered at the location predicted by the cubes. The returning wasps pinpointed the cube-defined position at once."),
("The wasps kept their landmark memory while the barrier stood.",
 "Cube-based search recovered immediately, so the stored information about the cubes survived the barrier trials. The barrier changed whether that memory guided search, through its effect on the view. Visual context therefore **gates** access to a stored landmark memory."),
]

S[17] = [
("Two models describe how distant and nearby cues share the work of homing.",
 "In a **sequential model**, the distant scene guides the wasp into the nest area and local landmarks take over for the final approach. In a **simultaneous model**, both belong to one stored scene that must match as a whole. The barrier experiment distinguishes the two."),
("The barrier results match the simultaneous model.",
 "With the far scene blocked, every tested wasp still reached the nest area, so the first stage of a sequential scheme was complete. The learned cubes stood in plain view, yet none of the wasps dug or hovered at the cube center. Cormons and Zeil present this as support for an earlier proposal, made for a related digger wasp, that homing wasps use distant and local cues at the same time."),
("Field observations fit the same picture.",
 "Heavy rain pits the sand and changes the local features around nests while the distant scene stays the same. After rain, wasps dug persistently over a broad area defined by the distant cues and eventually found the burrow by trial and error. Distant cues narrow the search to a region, and local cues within an intact scene narrow it to a point."),
]

S[18] = [
("A **masking control** removes access to a candidate source of information.",
 "Cormons and Zeil covered nest entrances with combinations of plexiglass, paper, cloth and frames. These covers changed access to **sand relief**, the small variations in surface shape around a nest. They also blocked odors and possible sound or vibration from the burrow."),
("Wasps still searched within a few centimeters of the true entrance under every cover.",
 "Covers raised 0.3 cm and 0.6 cm above the sand gave the same result. Removing several candidate local cues left localization accuracy unchanged. The search distributions stayed centered on the hidden burrow."),
("Earlier authors had proposed that wasps feel the looser sand over the burrow.",
 "Cormons and Zeil also considered that a wasp might sense changes in airflow, or in the echoes of its own wingbeats, over the hollow burrow. The covers placed a physical barrier between the wasp and each of these signals. Accurate search above the covers placed the guiding information in the visible surroundings."),
]

S[19] = [
("**Sensory sufficiency** asks whether one source of information can support a task when the others are removed.",
 "Cormons and Zeil placed a transparent inverted tray over each hidden nest. They pushed its walls into the sand to make an essentially airtight seal. The tray measured 5.9 × 5.9 cm and stood 3.4 cm high."),
("Returning wasps tried to dig over the entrance, away from the tray edges.",
 "The edges are where odor or air escaping from the burrow would be strongest. Digging centered over the entrance placed the guiding information in the view through the clear plastic. The transparent tray kept the whole visual scene available while sealing the nest surface."),
("The final approach to the nest is **visually guided**.",
 "Under the sealed tray, smell, sand texture, airflow and sound from the burrow were all removed, and accuracy remained. Vision therefore suffices for the last centimeters of the homing journey in this wasp. The title of the study states its conclusion directly: these digger wasps rely exclusively on visual cues when pinpointing their nest entrances."),
]

S[20] = [
("A cue is **necessary** if removing it abolishes a behavior and **sufficient** if the behavior persists when that cue is the sole one available.",
 "The two claims require opposite manipulations. The barrier removed part of the visual scene and abolished landmark use, which tests necessity. The covers and the sealed tray removed nonvisual local information and spared vision, which tests sufficiency."),
("The two designs combine into one result for the final approach.",
 "Blocking the far scene ended landmark use, and masking smell, sand relief, sound and airflow left accuracy unchanged. The visual panorama is therefore needed, and vision is enough. Burrow entrances in this species are closed and camouflaged, so the wasp finds an entrance that offers no visible opening."),
("The authors propose an **ultimate** reason for this **proximate** arrangement.",
 "A scent mark at the entrance could guide parasites and predators to the hidden brood, whereas a memorized view is private information. Wind-shifted sand would also quickly degrade chemical marks. Visual navigation thus keeps the camouflaged nest concealed from enemies that hunt by smell."),
]

S[21] = [
("A **level of analysis** is the scale at which a mechanism is described.",
 "Levels range from the intact animal through circuits and single neurons to the membrane of one cell. A **circuit** is a connected network of neurons. Neuroethology moves across these levels to explain how a natural behavior is produced."),
("Cormons and Zeil measured wasp search at the level of the whole animal.",
 "Across masking conditions, digging stayed centered near the burrow with characteristic errors of a few centimeters. The spread of attempts stayed similar whether or not local nonvisual cues were available. These measurements give a precise behavioral description of the information the wasp uses."),
("The snapshot model describes the wasp's task as a **computation**.",
 "Comparing a stored view with the current view is a computation carried out by the visual system. Tinbergen argued that physiology and behavior share causal questions at different levels. The behavioral result specifies the computation, and the membrane studies that follow explain how single neurons generate the electrical signals every circuit uses."),
]

S[22] = [
("The **membrane potential** is the voltage difference across a cell membrane.",
 "In 1952, Hodgkin and Huxley described the current crossing the membrane of the squid giant axon. They divided it into a **capacitive current**, which charges the membrane, and **ionic currents** carried mainly by sodium and potassium. **Capacitance** describes the charge stored across the thin membrane."),
("**Conductance** measures how readily current flows through a pathway for a given driving force.",
 "The equivalent circuit places a membrane capacitance in parallel with a sodium conductance, a potassium conductance and a small leak conductance. The leak carries a small current made up mostly of other ions, such as chloride. **Voltage-clamp** experiments supplied the time-dependent sodium and potassium conductances used in the circuit."),
("The model explained electrical excitation through measurable membrane processes.",
 "Changing conductances to sodium and potassium generate the nerve impulse. **Ion channels** are the membrane pathways through which these ions cross, and each conductance in the circuit describes the combined behavior of many such pathways. The Hodgkin and Huxley description became the foundation for analyzing excitable cells throughout the animal kingdom."),
]

S[23] = [
("A **voltage clamp** holds membrane voltage at a value set by the experimenter and measures the current needed to keep it there.",
 "Hodgkin and Huxley stepped the squid axon membrane from rest to new fixed voltages. Each step produced a characteristic pattern of current over a few milliseconds. These current records were the raw data for the whole analysis."),
("The model predicted the clamp currents from the separately measured conductances.",
 "At 4°C, Hodgkin and Huxley calculated the current expected at each voltage step from the sodium, potassium and leak components. The calculated traces matched the recorded traces in size and timing across voltage steps. Currents were expressed as **current density**, current per unit area of membrane."),
("The clamp current has an early **inward** phase followed by a later **outward** phase.",
 "Sodium entering the axon carries the early inward current. Potassium leaving the axon carries the delayed outward current that follows. Separating these two phases in time allowed each ionic component to be studied on its own."),
]

S[24] = [
("In a free membrane, voltage and ionic current drive each other.",
 "A voltage change alters conductances, the altered conductances change the current, and that current shifts the voltage again. During a natural spike, sodium conductance rises because voltage rises, and voltage rises because sodium conductance rises. A recording of a free spike captures the combined result of this loop."),
("The voltage clamp opens this loop.",
 "A **feedback amplifier** compares the membrane voltage with a command value and injects whatever current cancels the difference. Charging the membrane to its new voltage takes a brief pulse of capacitive current. After that pulse, the injected current equals the ionic current crossing the membrane."),
("Holding voltage fixed also fixes the **driving force** on each ion.",
 "At a constant voltage, the distance from each ion's equilibrium potential is constant. A rising current at that voltage therefore means a more open pathway, which is a rise in conductance. This step converted current records into the time courses of sodium and potassium conductance."),
]

S[25] = [
("**Depolarization** makes the inside of the membrane less negative, and **repolarization** returns it toward rest.",
 "Hodgkin and Huxley measured potassium conductance during a 25 mV depolarization and after the voltage returned to rest. The axon was bathed at 21°C in choline seawater, a solution with its sodium replaced. Under these conditions the recorded current was carried mainly by potassium."),
("Potassium conductance rose after a **delay** and fell after repolarization.",
 "The rise followed an S-shaped time course, slow at first and then faster. The fall after repolarization was a smooth exponential decline that began at once. The two time courses differed in shape, so the conductance depended on the membrane's recent history as well as its present voltage."),
("Hodgkin and Huxley described this history with a **gating variable**.",
 "They wrote potassium conductance as a maximum value multiplied by the fourth power of a variable, n, that rises and falls at voltage-dependent rates. The fourth power produces the delayed, S-shaped rise, while the decline stays a simple exponential. The variable n became a model of the gates that open and close potassium channels."),
]

S[26] = [
("Ions cross an open pathway down their **electrochemical gradient**, the combined push of concentration difference and voltage.",
 "Sodium is more concentrated outside the axon and potassium inside. At the resting voltage, sodium flows inward and depolarizes the membrane. Potassium flows outward and drives the membrane toward a more negative potential."),
("Each ion has an **equilibrium potential**, the voltage at which electrical and concentration forces balance.",
 "Sodium's equilibrium potential is strongly positive and potassium's is negative, so they sit on opposite sides of rest. The **driving force** is the distance between the membrane voltage and that value. Current through a conductance grows with both the conductance and the driving force."),
("Replacing external sodium with **choline** isolates the potassium current.",
 "Choline is a cation that keeps the ionic strength of the solution while staying out of the sodium pathway. Removing external sodium removes the early inward current and leaves the potassium gradient intact. Comparing currents with and without external sodium split the total current into its sodium and potassium parts."),
]

S[27] = [
("**Voltage dependence** means that the membrane potential controls how a membrane process behaves.",
 "Hodgkin and Huxley measured potassium conductance in one squid axon at about 6 to 7°C. They imposed depolarizations ranging from 6 to 109 mV. Each voltage step produced its own conductance curve."),
("Larger depolarizations produced larger and faster rises in potassium conductance.",
 "With small steps the conductance rose slowly to a low level. With large steps it rose quickly to a high level. The size and the speed of the potassium response both grew with the strength of depolarization."),
("One kinetic description reproduced all of these curves.",
 "Hodgkin and Huxley compared the experimental points with curves calculated from a common set of equations. The voltage-dependent rate constants set the speed and size of the rise at each voltage. A single voltage-controlled process therefore accounts for potassium conductance across the full range of voltages tested."),
]

S[28] = [
("**Inactivation** is a decline in conductance while the depolarization that opened it continues.",
 "Hodgkin and Huxley estimated sodium conductance during maintained depolarizations from 6 to 109 mV. Sodium conductance rose rapidly and then declined while the voltage stayed constant. Potassium conductance, by contrast, stayed high for as long as the depolarization lasted."),
("Two processes with different speeds shape the sodium conductance.",
 "**Activation** is fast and increases the ability of the sodium system to carry current. Inactivation is slower and reduces that availability over time. Hodgkin and Huxley modeled sodium conductance as an activation variable, m, raised to the third power and multiplied by an inactivation variable, h."),
("Inactivation makes the sodium current brief.",
 "The membrane can remain depolarized while the inward sodium current shuts itself off. The same voltage therefore produces different sodium conductances depending on how long the membrane has been depolarized. Larger depolarizations sped up both activation and inactivation, so the conductance peaked sooner and declined sooner."),
]

S[29] = [
("An **action potential** is a brief, regenerative change in membrane voltage.",
 "Hodgkin and Huxley combined their measured sodium and potassium kinetics with the membrane capacitance. They used the equations to calculate how the membrane responds to brief stimuli. They then compared the calculated responses with recordings from the squid axon."),
("The model reproduced the **threshold** for firing.",
 "At 6°C, initial depolarizations of 6 and 7 mV produced different calculated outcomes, one decaying back toward rest and the other producing a spike. Larger stimuli produced full spikes after shorter delays. Above threshold, spikes started by different stimuli converged on nearly the same trajectory."),
("**Regeneration** means that a voltage change recruits processes that amplify that same change.",
 "Once regeneration begins, the size and shape of the spike depend on the membrane's properties instead of on the stimulus. This property makes the action potential an **all-or-none** event, the same size each time it fires in a given axon. The calculated spikes matched recorded spikes in shape and timing, giving the first quantitative account of the nerve impulse."),
]

S[30] = [
("A small depolarization opens some sodium conductance, and sodium entry depolarizes the membrane further.",
 "The added depolarization opens still more sodium conductance. This **positive feedback**, in which an effect strengthens its own cause, drives the rising phase of the spike. The rise continues while inward sodium current exceeds the outward potassium and leak currents opposing it."),
("**Threshold** is the voltage at which that balance tips.",
 "Just below it, outward current wins and the membrane returns to rest. Just above it, inward current wins and the rise runs to completion. A tiny difference in starting voltage therefore produces an all-or-none difference in outcome, as with the 6 and 7 mV stimuli."),
("Threshold is set by the balance of currents.",
 "Anything that increases outward current or reduces available sodium conductance raises the voltage needed for inward current to win. Two slower processes end the spike: sodium inactivation removes the inward drive, and delayed potassium activation increases outward current. Sodium activation is fast enough to produce the rise before these slower processes catch up."),
]

S[31] = [
("**Propagation** is the spread of an impulse along a nerve fiber.",
 "Hodgkin and Huxley extended their membrane equations to include **longitudinal current**, the current flowing inside the axon between neighboring regions. Current from an excited region spreads to the next region and depolarizes it to threshold. Each region then generates its own spike, so the impulse travels at full size."),
("The model predicted the speed of the impulse.",
 "For a propagated response at 18.5°C, the calculated waveform closely matched the recorded spike. The calculation gave a conduction velocity of 18.8 m/s. The measured velocity in the same fiber was 21.2 m/s."),
("Propagation is a property of the fiber in space as well as of the membrane in time.",
 "Hodgkin and Huxley computed the velocity from the membrane kinetics, the axon's radius and the resistance of its internal fluid. Current spreads farther and faster inside a wide axon, because its internal resistance is low. The large diameter of the squid giant axon is the reason it conducts impulses so quickly."),
]

S[32] = [
("The **refractory period** is the interval after a spike when a second spike is impossible or needs a stronger stimulus.",
 "Hodgkin and Huxley applied a second stimulus at different delays after a first spike. The experiments and calculations were made at 6°C. They compared the calculated responses with recordings from the squid axon."),
("Responsiveness recovered gradually after each spike.",
 "Early second stimuli produced little regenerative response. Later stimuli produced progressively larger responses, and spikes during partial recovery had altered shapes. The calculated responses matched the recovery pattern in the recorded traces."),
("Two leftover states cause refractoriness.",
 "After a spike, potassium conductance stays elevated for a while, which increases outward current. Sodium inactivation also takes time to wear off, so fewer sodium pathways are available. During the **absolute refractory period** no stimulus produces a full spike, and during the **relative refractory period** a stronger stimulus does."),
]

S[33] = [
("During propagation, current from an active region spreads along the axon in both directions.",
 "Ahead of the impulse the membrane is rested, so it reaches threshold and fires. Behind the impulse, sodium conductance is still inactivated and potassium conductance is still elevated. The spreading current therefore starts a new spike ahead of the impulse and leaves the membrane behind it silent."),
("Refractoriness sets the **direction** of conduction.",
 "The impulse leaves a stretch of refractory membrane in its wake. A spike started at one end of a fiber therefore travels to the other end as a single event. An axon stimulated in the middle sends impulses both ways, and in the intact animal impulses usually start at one end, such as a sensory ending."),
("Refractoriness also caps how often an axon can fire.",
 "Each spike waits for sodium availability to recover before the next can begin. Every impulse in a fiber has nearly the same size, so stimulus strength is carried by the number and timing of impulses. A stronger input produces more impulses, closer together, up to the rate that refractoriness allows."),
]

S[34] = [
("**Vocal learning** is the modification of vocal output through experience with sounds.",
 "Zebra finch males learn their song from an adult male tutor. Fehér and colleagues separated young males from adult song early in development. They compared the resulting **isolate songs** with species-typical songs recorded in established colonies."),
("Normal zebra finch song is built from **motifs**, repeated sequences of distinct syllables.",
 "Tutored males repeated the same motif several times in a row. Isolate songs contained prolonged or stuttered units with less regular timing. **Spectrograms**, records of sound frequency over time, captured these differences on a 200 ms scale over frequencies up to 8 kHz."),
("A tutor provides a **developmental input** that shapes song over weeks.",
 "Hearing a tutor gives the young bird a model that it memorizes and later uses to guide its own practice. Isolate males keep the full capacity to sing and build their songs with the same vocal system. The tutor's song determines the form that this capacity produces."),
]

S[35] = [
("A **behavioral phenotype** is a measurable form of behavior.",
 "Fehér and colleagues measured zebra finch song at three timescales. **Spectral features** were measured over 10 ms, the persistence of acoustic structure over 10 to 100 ms, and **rhythm** over 200 to 1,000 ms. Each timescale captures a different level of song organization."),
("Isolate songs differed from wild-type songs at every timescale.",
 "They had lower **frequency modulation**, the change in pitch over time within a sound. They had longer **acoustic states**, stretches in which successive spectral patterns stay similar. Their rhythm was also less organized than the rhythm of wild-type song."),
("The authors described song with **feature distributions** across many renditions.",
 "Each bird's song was summarized by the full range of values for each feature, instead of one preferred example. Distributions from isolates and wild-type birds could then be compared feature by feature. This method allowed each feature to be tracked separately as song changed across generations of learners."),
]

S[36] = [
("**Biased imitation** is copying that changes a feature in a consistent direction.",
 "Fehér and colleagues paired juvenile males with adult isolate tutors. Each tutor and pupil lived together in a sound-isolated chamber. The researchers checked that each tutor's song stayed stable during the tutoring period."),
("Pupils shortened unusually long tutor syllables.",
 "One tutor syllable averaging 367 ms was copied with an average duration of 243 ms. Across many tutor and pupil pairs, syllables shorter than about 230 ms were copied close to their original duration. Longer syllables were consistently shortened."),
("Pupils took their syllables from the tutor and edited them as they learned.",
 "Each pupil reproduced the tutor's syllable material, so the tutor remained the source of the song. The duration changes followed a rule, cutting long syllables toward the normal range. Copying with this built-in edit gave the pupil's song a structure closer to wild-type song than the tutor's."),
]

S[37] = [
("**Syllable abundance** is the share of a song occupied by one syllable type.",
 "Many isolate tutors sang songs dominated by a single repeated syllable. Fehér and colleagues measured how often that syllable appeared in the songs their pupils learned. They compared its abundance in the tutor song with its abundance in the pupil song."),
("Pupils reduced the dominant syllable to about 20 to 30% of their song.",
 "They kept the tutor's syllable but sang it less often. The pupils also arranged their syllables into more structured motifs. The learned songs became more balanced in syllable use than the songs of their tutors."),
("The identity of a learned sound and its frequency of use are separate properties of song.",
 "A pupil can copy the sound of a syllable closely while changing how often it sings it. Both duration and abundance were edited in the direction of wild-type song. Pupils of isolate tutors built more typical song from abnormal material, so species-typical structure can emerge without a normal model."),
]

S[38] = [
("Imperfect copying can change a song in two ways.",
 "**Random error** scatters copies around the model in no particular direction, so over generations a song drifts. A **copying bias** alters copies in a consistent direction. Repeated learning with a bias moves song toward the range that the bias favors."),
("Fehér and colleagues found a copying bias.",
 "Pupils matched tutor syllable durations within roughly the wild-type range, whose middle half spans about 67 to 180 ms, and shortened longer syllables. Abundance followed the same rule: copied when typical, reduced when one syllable dominated. The whole tutor and pupil relationship shifted, instead of pupils scattering around perfect copies."),
("The bias acts on atypical features and spares typical ones.",
 "Large deviations are corrected strongly and small ones weakly. The largest change therefore comes in the first generation, with smaller changes in later generations. In wild colonies, the same bias keeps song within species-typical bounds despite copying errors in every generation."),
]

S[39] = [
("A **tutoring generation** is one cycle in which a learner acquires song and later serves as the model for another learner.",
 "Fehér and colleagues started lineages from isolate founders. Each pupil became a tutor when it reached adulthood at about 120 to 140 days. The next pupil then learned from it in the same controlled setting."),
("Song moved toward the wild-type distribution over three to four learning generations.",
 "Sustained acoustic states became shorter across generations. Spectral and rhythmic features also became more typical. Each learner started from the altered song of its own tutor, and the changes accumulated along the lineage."),
("This process is **cultural transmission**, the passage of behavior through social learning.",
 "Tutors and pupils in a lineage could be genetically unrelated, so the change traveled through learning instead of genes. Three to four generations were enough to rebuild species-typical song from an isolate starting point. Culture in zebra finches restores song structure within a few generations."),
]

S[40] = [
("Fehér and colleagues founded an acoustically isolated **colony** with an isolate male and females.",
 "Normal adult song was absent from the colony from the start. New males hatched in the colony learned from the birds around them. The researchers followed the colony for two years and recorded the songs of successive clutches."),
("Colony songs moved toward wild-type characteristics across successive clutches.",
 "The change paralleled the change seen in the controlled tutor and pupil lineages. **Rhythm** approached the normal pattern especially quickly in the colony. Other features changed more gradually across successive generations of learners."),
("Social life in the colony adds several routes for shaping song.",
 "Young males in the colony could hear many potential tutors and choose among them. Females could respond to male song, and males competed with one another. With all of these social factors present, the colony converged on the same wild-type endpoint as the one-to-one lineages."),
]

S[41] = [
("Isolate song is the output of an inherited **learning system** that received no model.",
 "The genome supplies copying biases and a range of acceptable features. Species-typical song appears when those biases act repeatedly on song material. The pupils' systematic edits reveal this inherited rule, since they appear even when the available model is abnormal."),
("Fehér and colleagues call wild-type song a **multigenerational phenotype**.",
 "It is partly encoded in the founders' genes and partly in the social environment. It needs several learning generations to be fully expressed. Pupils were unrelated to their tutors, so learning carried the change along the lineage, while biases shared by all the birds set its endpoint."),
("Ontogeny can extend beyond one lifetime.",
 "Birds with the same inherited predispositions sing isolate song in one generation and near wild-type song a few generations later. The development of one bird's song depends on what its tutor learned, which depended on the tutor's own tutor. The authors propose testing whether gene expression and neuronal reorganization in the song system also change in an orderly way across such generations."),
]

S[42] = [
("**RNA interference** reduces the expression of a target gene.",
 "Short RNA sequences guide the cell's machinery to suppress the target's **messenger RNA**, the template used to make protein. Haesler and colleagues delivered **short hairpin RNA** against FoxP2 with a **lentiviral vector**. A viral vector carries an experimental construct into cells."),
("The knockdown was placed in Area X before tutoring began.",
 "Injections were made on day 23 after hatching, and each pupil lived with a tutor from day 30. The virus also carried a **reporter** gene that made infected cells fluorescent. Reporter fluorescence marked the infected region, while the hairpin reduced FoxP2 in those same cells."),
("The design tests a molecular cause of developmental learning.",
 "The researchers changed one gene in one nucleus at a chosen age and then measured adult song. Adult songs of knockdown birds were compared with songs of birds that received control constructs. A difference between these groups identifies FoxP2 in Area X as a contributor to how song is learned."),
]

S[43] = [
("**Specificity** means that a manipulation acts on its intended target.",
 "Haesler and colleagues designed two different hairpin RNAs, each directed at a different part of the FoxP2 sequence. They also made a **nontargeting** hairpin that matches no finch gene. Two independent hairpins against one gene check that the effect comes from the target."),
("Both FoxP2 hairpins reduced FoxP2 protein in cultured cells.",
 "FoxP1, the closest relative of FoxP2, stayed comparatively unaffected. The protein measurements included **actin** as a loading control. Equal actin bands confirm that each sample contained the same amount of material, so a weaker FoxP2 band reflects less FoxP2."),
("A **transcription factor** controls the expression of many downstream genes.",
 "FoxP2 binds DNA and regulates the transcription of other genes. Reducing FoxP2 therefore changes the activity of a whole set of genes in the affected neurons. The knockdown tests the role of this regulatory protein in song learning."),
]

S[44] = [
("**Knockdown** is a partial reduction of gene expression, distinct from deletion of the gene.",
 "Haesler and colleagues measured FoxP2 RNA and protein in Area X after viral delivery. Tissue comparisons used a control injection in the opposite hemisphere. The opposite hemisphere supplied a matched comparison within the same brain."),
("FoxP2 messenger RNA fell by about 70% in the infected region.",
 "The measurement was made at day 50 after hatching, during song learning. **Immunofluorescence**, labeling of a protein with fluorescent antibodies, revealed weaker FoxP2 staining in targeted tissue. The reduction seen in cultured cells therefore also occurred in the living brain."),
("The infected volume covered about one fifth of Area X.",
 "The knockdown reduced FoxP2 within a portion of the nucleus. Reporter labeling located the infected cells, and FoxP2 labeling measured the protein in the same tissue. A partial reduction in a fraction of Area X was enough to change how the birds learned song."),
]

S[45] = [
("RNA interference could alter song through effects unrelated to FoxP2.",
 "Possible side effects include viral infection, activation of the cell's silencing machinery, injection damage and neuron loss. The **shGFP** hairpin targets the fluorescent reporter, a protein from jellyfish, instead of a finch gene. It engages RNA silencing while leaving every native protein intact."),
("Each control addresses one alternative explanation.",
 "The nontargeting hairpin controls for infection and for expressing a foreign hairpin. The infected volume was similar across groups, and staining revealed no added cell death and no change in neuron density. Most infected cells were neurons, the cell type that expresses FoxP2 in this nucleus."),
("Lesions of juvenile Area X produce a different song from FoxP2 knockdown.",
 "Lesioned birds sing unusually long syllables in an inconsistent order. Knockdown birds instead omitted syllables and copied others imprecisely. The distinct phenotype indicates that reduced FoxP2 changes how surviving neurons work, which differs from the effect of damage."),
]

S[46] = [
("**Imitation completeness** is how much of the tutor's song appears in the pupil's song.",
 "Haesler and colleagues compared adult songs after FoxP2 knockdown with songs of control pupils. One control group received the nontargeting hairpin, and the other received the shGFP hairpin. A **similarity score** summarized how much tutor material each pupil matched."),
("Knockdown pupils omitted tutor syllables or copied them imprecisely.",
 "Some pupils from different treatment groups shared the same tutor. For these pupils, mean similarity scores were about 62 for knockdown birds and 83 for controls. Using the same tutors across groups removed tutor song quality as an explanation for the difference."),
("Knockdown birds sang complete songs that left out parts of the tutor model.",
 "The syllables they did sing were recognizable copies of tutor syllables. The missing syllables mark material that the bird heard during tutoring and never incorporated into its own song. Completeness therefore measures how fully a young bird acquires its model."),
]

S[47] = [
("**Imitation accuracy** measures how precisely a pupil's syllable matches the tutor's syllable.",
 "Accuracy applies to syllables the pupil has copied, whereas completeness asks which syllables were copied at all. Haesler and colleagues scored the two separately. This separation divides learning into acquiring a syllable and reproducing it well."),
("Accuracy scores were about 72 for knockdown pupils and 74 for controls sharing the same tutors.",
 "The difference in completeness between the groups was larger than the difference in accuracy. Syllable duration diverged more from the tutor in knockdown birds. The acoustic structure of their syllables also differed more from the model."),
("The paper also measured **acoustic entropy**.",
 "Entropy describes the spectral noisiness of a sound, from pure tones to broadband noise. It captures the acoustic structure within a syllable, independent of how many syllables were learned. Changes in entropy and duration reveal that knockdown altered the fine structure of copied syllables as well as which syllables were copied."),
]

S[48] = [
("**Performance variability** is the variation among repeated productions of the same action.",
 "A **rendition** is one performance of a syllable. Haesler and colleagues compared many renditions of the same syllable within each adult bird. Variability within a bird differs from accuracy, which compares the bird with its tutor."),
("Knockdown birds sang less consistent syllables.",
 "Their syllables varied more in acoustic form from one rendition to the next. Syllable durations were also more variable. Control birds produced highly stereotyped renditions, as adult zebra finches normally do."),
("Stable adult song depends on FoxP2 in Area X during development.",
 "Knockdown pupils acquired recognizable syllables, and their performance stayed inconsistent into adulthood. Adult zebra finch song normally stabilizes, or **crystallizes**, near day 90 after hatching. Reduced FoxP2 during learning left adult song more variable than normal crystallized song."),
]

S[49] = [
("A **developmental trajectory** is the change in a phenotype through time.",
 "Haesler and colleagues recorded songs at days 65, 80 and 90 after hatching. Measuring several ages reveals when a deficit appears and how it changes. These recordings tracked both imitation accuracy and variability."),
("Knockdown pupils fell behind early and stopped improving.",
 "By day 65 they were already less accurate than controls. Control birds kept improving after day 80, whereas knockdown birds stayed at the same level. The gap between the groups therefore widened late in learning."),
("Variability followed a different time course from accuracy.",
 "At day 65, variability was similar in knockdown and control birds. Toward adulthood, variability increased in knockdown birds. The authors proposed that knockdown impairs the adjustment of song toward the memorized tutor model."),
]

S[50] = [
("Song learning has two overlapping phases.",
 "In the **sensory phase**, from about day 25, a young male memorizes the tutor song. In the **sensorimotor phase**, he practices, moving from quiet **subsong** through **plastic song**. He matches his own song to the memorized model until it stabilizes near day 90."),
("A **reinforcement** account proposes that variable renditions are produced and the closest matches to the model are strengthened.",
 "In Area X, FoxP2-expressing **spiny neurons** receive glutamate input from the song nucleus **HVC**, which is active during singing. They also receive **dopamine** input from the midbrain, a candidate reinforcement signal. Area X therefore receives a signal about the song being sung and a signal that could report whether a rendition was better or worse than expected."),
("Learning by reinforcement depends on hearing one's own voice.",
 "The bird compares its practice songs with the memorized tutor song through **auditory feedback**. Deafening juveniles or disrupting their feedback produces abnormal song. The FoxP2 knockdown phenotype overlaps with these feedback deficits, so the authors place the deficit in auditory-guided motor learning."),
]

S[51] = [
("**Motivation** is a state-dependent readiness to perform an action, measured through behavior.",
 "Poláček and colleagues tested tree sparrows, *Passer montanus*, during egg laying and during incubation. They placed flat cardboard objects in nests and recorded whether and when the birds removed them. Removal behavior measured the birds' readiness to clear objects from the nest."),
("The objects varied one feature at a time around a standard egg-shaped model.",
 "The standard model was about 19.4 mm long, matching a normal egg. Other objects differed from it in size, color or shape. Most objects were removed within the 60 minute observation period, and the timing depended on the object and on the breeding stage."),
("Flat objects make removal physically easy.",
 "A real egg is rounded and smooth, and the bird must grasp it or puncture its shell to remove it. A flat piece of cardboard can be picked up and carried with little difficulty. Lowering this motor demand allows the experiment to measure which object features prompt removal."),
]

S[52] = [
("**State dependence** means that the effect of a stimulus changes with the animal's condition.",
 "Poláček and colleagues presented tree sparrows with flat egg-like objects about 15.0, 19.4 or 23.3 mm long. The objects matched in material and general appearance. Removal was recorded through a 60 minute observation period."),
("During egg laying, larger objects were removed faster.",
 "Normal-sized objects were removed at intermediate speed, and small objects most slowly. During incubation, the size ordering largely disappeared. The same objects therefore produced different responses at different breeding stages."),
("**Latency** is the time between a defined event and the response.",
 "Here latency ran from the bird's first entry into the nest until it emerged carrying the object. The published curves track how many objects remained in nests over time. Breeding stage changed how strongly size affected latency, an interaction between stimulus features and internal state."),
]

S[53] = [
("**Stimulus discrimination** is responding differently to stimuli that differ in one property.",
 "Poláček and colleagues compared flat white, normal-colored and dark egg-shaped objects. All three matched the standard model in size. **Lightness**, how light or dark an object appears, was the feature that varied."),
("White objects were removed faster than dark objects.",
 "The difference held over the 60 minute observation period. The researchers also compared each object's lightness with the lightness of the bird's own clutch. Removal speed followed the object's own lightness, independent of how closely it matched the bird's eggs."),
("The authors linked fast removal of pale objects to **nest sanitation**.",
 "Nest sanitation is the removal of unwanted material from a nest. Parents remove eggshell fragments and nestling **faecal sacs**, which are pale. White objects resemble this waste material, so the response to them matches a cleaning task."),
]

S[54] = [
("An **adaptive explanation** attributes a trait's evolution to consequences that favored it.",
 "Poláček and colleagues asked whether nest sanitation could be the evolutionary background for removal of parasitic eggs. **Brood parasites** lay their eggs in other birds' nests, and hosts that remove those eggs avoid raising the parasite's young. A cleaning behavior that already removes foreign objects could have been refined into a defense against parasite eggs."),
("Square and egg-shaped objects were removed at similar speeds.",
 "The two shapes matched in surface area and color, and removal was followed for 60 minutes. Shape produced no clear overall difference in removal latency. The birds treated both shapes as foreign material to be cleared."),
("Real added eggs were usually incubated instead of ejected.",
 "When the researchers added real eggs to nests, the birds frequently continued incubating. The general tendency to remove foreign objects was strong, while specific removal of egg-shaped objects was weak. This pattern fits a removal behavior rooted in nest cleaning, which the authors propose as the ancestral precursor of egg rejection."),
]

S[55] = [
("A bird that keeps a foreign egg may have missed it, lacked the motivation to remove it, or been physically unable to remove it.",
 "All three causes end in the same outcome, an egg left in the nest. Counting ejections of real eggs records the outcome without its cause. Comparing real eggs with easily carried objects isolates the motor step."),
("Tree sparrows ejected real added eggs in 2 of 19 cases but removed 81.7% of flat objects within an hour.",
 "Removal was common when the object was easy to carry and rare for a real egg. The authors identify the difficulty of grasping a rounded egg as a major barrier to ejection. The birds were ready to clear their nests, and the physical act of removal was the main obstacle."),
("Breeding stage and sex also changed removal.",
 "Size affected removal mainly during laying, when a parasitic egg could still hatch alongside the host's own clutch. White objects went fastest during incubation, the stage when parents clean the nest. Females removed objects in 21 of 22 opportunities and males in 4 of 11, so females did most of the removal."),
]

S[56] = [
("An **effector** is a structure that produces an action.",
 "Barber and colleagues identified the structures moths use to make ultrasound. They combined recordings of the sounds with anatomical inspection of the body. They then manipulated candidate structures to test which ones produce sound."),
("In *Mittonia hampsoni*, modified scales on the **tegula** produce sound during wingbeats.",
 "The tegula is a small structure at the base of the forewing. The modified scales take part in **percussive** sound production with each wingbeat. **Ablation**, removing or disabling the scales, confirmed their role in producing the sound."),
("Different moths make similar sounds with different effectors.",
 "Some species rub modified scales together, while others buckle stiff cuticular plates called **tymbals**. These distinct structures produce sounds that serve similar anti-bat functions. Similar acoustic behavior evolved repeatedly from different body parts, matching the multiple origins of moth ultrasound."),
]

S[57] = [
("**Aposematism** is signaling that warns a predator that prey is defended.",
 "Barber and colleagues measured the anti-bat sounds of 33 Ecuadorian moth species. A **dimensionality-reduction** method summarized many acoustic measurements in a few coordinates. Grouping similar sounds in these coordinates produced five acoustic clusters."),
("Each cluster contained at least one genus that bats found unpalatable.",
 "Most clusters also contained moths that bats readily ate. Defended and undefended moths therefore shared similar sounds. This pattern fits a community of acoustic warning signals and their mimics."),
("Warning signals work through **predator learning**.",
 "A bat that attacks a defended moth and gets a bad meal learns to pair the sound with that outcome. Afterward, the sound by itself can stop an attack. Every moth in a cluster gains protection from each bat that has learned the shared sound."),
]

S[58] = [
("A warning sound is **honest** when the prey is defended and a **bluff** when a palatable moth copies the warning of a defended one.",
 "In **Batesian mimicry**, a palatable mimic exploits bats' learned avoidance of a defended model. In **Müllerian mimicry**, defended species share one signal, so a bat learns one lesson that protects all of them. A Batesian mimic is a cost to its model, while Müllerian co-mimics share the cost of educating predators."),
("Barber and colleagues tested palatability with the sound-producing structures disabled.",
 "With the clicks silenced, a bat's rejection reflected the moth's taste. A trial counted when the bat ate a known palatable moth both before and after the test moth, confirming that the bat was hungry. Partly eaten moths received intermediate scores, with head, thorax and abdomen weighted differently."),
("The palatability results assign moths to candidate mimicry roles.",
 "Palatable calpines and sphingids shared a cluster with an unpalatable dalcerid, a candidate **Batesian** group. Geometrids grouped with a tiger moth, a candidate **Müllerian** group. Mimicry in this moth community therefore spans both forms, with sound as the shared warning signal."),
]

S[59] = [
("**Duty cycle** is the fraction of an interval occupied by sound.",
 "Earlier bat and moth studies found that sounds with a duty cycle above about 18% can interfere with a bat's sonar. Barber and colleagues applied this criterion to the sounds they recorded. Lineages above the criterion became candidates for sonar jamming."),
("**Sonar jamming** disrupts the bat's processing of its returning echoes.",
 "Dense clicks arriving during an attack interfere with the bat's processing of echoes from the moth. The mapping indicated independent origins of possible jamming in at least six subfamilies. Jamming therefore joins warning and mimicry as a third proposed function of moth ultrasound."),
("Deploying a jamming sound requires an ear.",
 "One high-duty-cycle group lacked ears. These moths have no in-flight cue that a bat is approaching, so they have no way to time their sound to an attack. Detection, sound production and timing all have to be present for jamming to protect a moth in flight."),
]

# Key takeaways (slide 60): (bold lead, rest) for each of the six boxes, in deck order.
TAKEAWAYS = [
("Four questions organize the study of behavior.", "Causation, ontogeny, survival value and evolution each call for their own evidence about one behavior."),
("Proximate causes include development.", "Sensory cues, membrane mechanisms and the experience that builds behavior explain how a behavior comes about within the animal."),
("Ultimate explanations combine consequences and history.", "Palatability tests reveal present function, and phylogenies reveal when and how often a trait arose."),
("Targeted manipulations identify causes.", "Cue shifts, reversals, masking, molecular controls and shared tutors each isolate one candidate cause."),
("Neural mechanisms span levels.", "Ionic conductances generate the spike, FoxP2 in Area X shapes song learning, and visual scene matching guides the wasp home."),
("Learning and inheritance interact.", "Inherited copying biases act on tutor song in every generation and rebuild species-typical song through cultural transmission."),
]

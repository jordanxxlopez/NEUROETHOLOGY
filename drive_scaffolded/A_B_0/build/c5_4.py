# Lecture 0 Version 4 (introductory survey), slides 47-59 and Key takeaways. Part IV: modern neuroethology.
S = {}

S[47] = [
("Modern neuroethology uses many tools that the founders of the field could only dream of. The first major tool is the **neural recording**, which measures the electrical activity of neurons while an animal senses or behaves.",
 ["Each nerve impulse appears in a recording as a sharp **spike**.",
  "The pattern of spikes shows when a neuron is active and how strongly."]),
("An **electrode** is a fine conductor that picks up electrical signals from nearby neurons. Scientists can place a thin wire hook around a **locust's** nerve cord and record its neurons while showing it moving objects.",
 ["An **amplifier** makes the tiny electrical signals large enough to measure.",
  "Some locust neurons fire bursts of spikes just before the animal escapes."]),
("Neural recordings reveal the **timing** of brain activity with great precision, down to thousandths of a second. Matching that timing to behavior shows which neurons are active when an animal makes a decision.",
 ["Recordings can be made in animals that are awake and behaving.",
  "Neural recording is a key method that the course returns to many times."]),
]

S[48] = [
("Another powerful tool is **calcium imaging**, which lets scientists watch many neurons at once. Active neurons take in **calcium**, and special molecules called **calcium indicators** glow brighter when calcium levels rise.",
 ["A microscope records the glow from each neuron.",
  "Indicators such as **GCaMP** are made by the animal's own cells after genetic modification."]),
("The **larval zebrafish** is ideal for calcium imaging because its body is small and **transparent**. Scientists can image activity across much of its brain while it swims and hunts.",
 ["A zebrafish larva's brain contains about **100,000** neurons.",
  "Imaging shows which brain areas become active as the fish spots and chases prey."]),
("Calcium imaging trades some speed for **scale**. It cannot follow every single spike as precisely as an electrode, but it shows activity across **many brain regions** at the same time.",
 ["Electrodes give precise **timing**.",
  "Calcium imaging gives a wide **map** of activity."]),
]

S[49] = [
("To understand how brain activity produces behavior, scientists must measure **both at the same time**. Modern setups record the brain, the eyes and the body together with several cameras.",
 ["A shared **clock** marks the exact time of every measurement.",
  "This lines up brain activity with each movement the animal makes."]),
("In zebrafish larvae, scientists can watch the brain light up as the fish **spots prey**, turns its eyes and flicks its tail. The order of these events helps reveal which neurons might **start** the hunt.",
 ["Neurons that become active **before** a movement are candidates for triggering it.",
  "Neurons that become active **after** may respond to the movement itself."]),
("Linking brain activity to behavior moment by moment is at the heart of modern neuroethology. It turns the question \"how does the brain produce behavior?\" into something that can be **measured**.",
 ["Recording alone shows that neurons and behavior **occur together**.",
  "Further experiments test whether the neurons actually **cause** the behavior."]),
]

S[50] = [
("**Computational neuroethology** uses computers to measure and analyze behavior in great detail. Modern cameras and software can track an animal's movements far more precisely than a human observer.",
 ["Computers can analyze hours of video that would take people weeks to score by hand.",
  "Detailed measurements reveal patterns too fast or subtle for the eye."]),
("In **pose estimation**, a computer learns to find body parts, such as the nose, ears and paws, in every frame of a video. Researchers label a few examples, and the software finds the same points in thousands of other frames.",
 ["Tools such as **DeepLabCut** use machine learning for this task.",
  "Pose estimation works on dogs, mice, flies, fish and many other animals."]),
("Tracking body parts turns a video into **numbers** that describe exactly how an animal moves. Scientists also check the computer's work against human labels to make sure the tracking is **accurate**.",
 ["A series of body positions over time describes a **movement**.",
  "Precise movement data can be compared directly with brain recordings."]),
]

S[51] = [
("Computers can also follow animals as they move through their **natural environments**. A **desert ant** may travel far from its nest, well beyond the view of a single camera.",
 ["Desert ants forage alone across hot, open ground.",
  "They navigate using landmarks and path integration."]),
("Researchers can follow an ant with a **moving camera** and use features of the ground, such as stones, to stitch the frames into one **map**. The ant's whole route can then be reconstructed, even over long distances.",
 ["Software works out how the camera moved between frames.",
  "The method needs no markers placed in the ant's environment."]),
("Mapped routes reveal where animals **search**, where they **turn** and which paths they **repeat**. These measurements help scientists understand how animals learn and remember their surroundings.",
 ["Natural routes provide realistic data for studying navigation.",
  "Computational tools let scientists study behavior in the wild in great detail."]),
]

S[52] = [
("Many animals live and move in **groups**, which makes tracking individuals difficult. When two animals cross paths in a video, a computer can easily mix up **who is who**.",
 ["Bees, fish and birds often move in crowded groups.",
  "Keeping track of each individual is essential for studying social behavior."]),
("Using **two or more cameras** from different angles helps solve this problem. Two **bumblebees** that seem to overlap in one camera's view may be clearly separate in another.",
 ["Combining views from several cameras gives each animal's position in **three dimensions**.",
  "This technique is called **triangulation**."]),
("Three-dimensional tracking lets scientists follow each individual through crowded scenes. It reveals how animals in a group **interact** and respond to one another.",
 ["Bees approaching a flower may fly above or below one another.",
  "Accurate tracking makes it possible to study **collective behavior**."]),
]

S[53] = [
("Computers can also reveal the **structure** of behavior, the order in which actions occur. A dusty **fruit fly** cleans itself in a predictable sequence, starting with its **head** and moving toward its body and wings.",
 ["Each cleaning action is a separate movement, such as sweeping the head or rubbing the legs.",
  "Different body parts compete for the use of the same legs."]),
("Breaking behavior into separate actions shows how an animal **chooses** what to do next. In grooming flies, the dirtiest high-priority body part gets cleaned first, and the fly moves on as each area becomes clean.",
 ["Grooming is a simple model for studying how animals make **choices** among actions.",
  "A sequence of actions is called a **behavioral sequence**."]),
("Fruit flies are a powerful model system because scientists have many **genetic tools** for studying their neurons. Researchers can link each step of a behavior to the specific neurons that control it.",
 ["The fruit fly brain contains about **100,000** neurons.",
  "Its entire brain wiring diagram has now been mapped."]),
]

S[54] = [
("Recording shows which neurons are active during a behavior, but **neural manipulation** tests whether those neurons actually **cause** it. Scientists turn specific neurons on or off and watch what happens to behavior.",
 ["If changing a neuron's activity changes the behavior, the neuron plays a **causal** role.",
  "Manipulation is the strongest test of a neuron's job."]),
("**Optogenetics** uses **light** to control neurons. Scientists add light-sensitive proteins to selected neurons, and then flashes of light switch those neurons on or off.",
 ["Optogenetics can target just one **type** of neuron.",
  "Light can switch neurons on and off within **milliseconds**."]),
("In one experiment, scientists made touch-sensing neurons in a fruit fly's **legs** sensitive to light. Flashing light under a walking fly made it **turn away** from the side that was stimulated, as if something had touched it.",
 ["The fly stayed free to walk and choose its own path.",
  "Neural manipulation is a central method that the course returns to often."]),
]

S[55] = [
("Every manipulation experiment needs a **control**, a comparison that rules out other explanations. A flash of light might affect an animal simply because the animal **sees** it.",
 ["Flies can see light, so a flash alone might make them turn.",
  "A control separates the effect of the light from the effect of the neurons."]),
("In the fruit fly experiment, **control flies** received the same flashes of light but did not have the light-sensitive protein in their touch neurons. Only the experimental flies turned consistently away from the light.",
 ["This showed that the turning came from activating the **touch neurons**.",
  "Control groups are essential in every kind of experiment."]),
("Careful controls make it possible to draw strong conclusions about **cause and effect**. They let scientists say with confidence that specific neurons produce specific behaviors.",
 ["Good experiments compare animals that differ in **only one way**.",
  "Controls are part of the logic of science across every field."]),
]

S[56] = [
("**Field neuroethology** studies animals in their **natural habitats**, where their behavior evolved. New technology allows scientists to record neural and behavioral signals outdoors.",
 ["Natural habitats include forests, oceans, deserts and lakes.",
  "Field studies show how animals behave under real conditions."]),
("**Weakly electric fish** living under thick mats of floating plants are hidden from cameras. Scientists placed **electrodes** in the water to pick up the fish's own electric signals and track where each fish swam.",
 ["Each fish's electric signal is slightly different, like a **signature**.",
  "The electrodes recorded through the **day and night**."]),
("Field recordings reveal behaviors that would be impossible to see in a laboratory. The electric fish were **more active at night** and preferred the sheltered interior of the plant mats.",
 ["Field studies connect neural signals to the **real lives** of animals.",
  "New technology keeps expanding what scientists can measure in the wild."]),
]

S[57] = [
("**Biologging** means attaching small devices to animals to record their behavior or surroundings. These devices travel with the animal wherever it goes.",
 ["Biologging devices include tags, cameras, microphones and GPS units.",
  "They can record for hours, days or even months."]),
("Scientists fitted wild **vampire bats** with tiny **wireless tags** that detect when two bats are close to each other. The tags revealed which bats spent time together inside their dark roost.",
 ["Vampire bats live in groups in caves and hollow trees.",
  "The tags were light enough for a small bat to carry."]),
("Biologging reveals **social relationships** that are hidden from human observers. Vampire bats that spend time together often **share food** with one another.",
 ["Vampire bats share blood meals with roost mates that failed to feed.",
  "Biologging lets scientists study social networks in wild animals."]),
]

S[58] = [
("Small **microphones** carried by animals can record the sounds of their **social world**. A recorder on a bird captures its own calls and the calls of the birds around it.",
 ["Recorders also measure **movement**, showing whether a bird is flying or resting.",
  "This reveals what a bird was doing each time it called."]),
("Researchers fitted wild **carrion crows** in Spain with small recorders. In these groups, several adults often help raise the young, so a nest can be a busy place full of calls.",
 ["Some nests also held a chick of the **great spotted cuckoo**, which lays its eggs in other birds' nests.",
  "The recordings captured parents, helpers and chicks."]),
("Computers using **machine learning** can sort thousands of recorded calls into types automatically. This makes it possible to study how animals communicate across whole days of natural life.",
 ["Machine learning finds patterns in large amounts of data.",
  "Biologging and computation together are opening up the study of wild animals."]),
]

S[59] = [
("Cameras carried by animals let scientists see the world **from the animal's point of view**. They reveal behavior that happens far from any human observer, such as deep underwater.",
 ["Animal-borne cameras are now used on seabirds, seals, sharks and whales.",
  "They record what animals see, chase and eat."]),
("**African penguins** wearing small cameras and depth recorders were filmed hunting schools of fish. The penguins found fish deep underwater and drove them **upward**, toward the surface.",
 ["Other seabirds then joined the hunt once the fish came near the surface.",
  "African penguins live along the coasts of **South Africa** and **Namibia**."]),
("Animal-borne recordings show how one animal's behavior affects others in its **ecosystem**. Together, modern tools let neuroethologists study the nervous system and behavior across the full range of an animal's life.",
 ["African penguins are an **endangered** species.",
  "Neuroethology today combines recording, computation, manipulation and field study to explain natural behavior."]),
]

TAKEAWAYS = [
    ("Neuroethology studies how nervous systems produce natural behavior.", "It begins with behaviors animals really perform, such as a seal following a fish's trail, and works inward to senses, neurons and circuits."),
    ("Neighboring fields study behavior from different angles.", "Ethology describes behavior, neuroscience studies neurons, behavioral ecology asks why behavior evolved, and comparative psychology and animal cognition study learning and thinking."),
    ("Every animal lives in its own sensory world.", "Von Uexküll's Umwelt idea explains why bees see ultraviolet, bats hear echoes and electric fish sense electric fields."),
    ("The field grew from great discoveries.", "Darwin, Pavlov, von Frisch, Lorenz and Tinbergen studied behavior; Hodgkin, Huxley and Bullock studied neurons; the 1973 Nobel Prize and the 1981 society marked the field's rise."),
    ("Natural behavior and many species guide the research.", "Studying animals in nature and choosing the right model system for each question reveal how brains solve real problems."),
    ("Modern tools connect neurons to actions.", "Neural recording, computational tracking, neural manipulation and field studies let scientists measure and test how brains produce behavior."),
]

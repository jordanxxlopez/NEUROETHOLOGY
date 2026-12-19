# Lecture 000 (55-slide version), Version 4 text, slides 20-37.
S = {}

S[20] = [
("While ethologists studied behavior, a second line of research explored the **electrical properties of nerve cells**. **Alan Hodgkin** and **Andrew Huxley** used the unusually large **giant axon** of the squid to record electrical changes from **inside** a nerve fiber.",
 ["An **axon** is the long part of a neuron that carries signals to other cells.",
  "The squid's giant axon is up to about half a millimeter across, wide enough to hold an electrode."]),
("In **1952**, Hodgkin and Huxley explained how the movement of **sodium** and **potassium ions** across the cell membrane produces the brief electrical signal called an **action potential**. Their mathematical model predicted the shape of a nerve impulse very closely.",
 ["Sodium rushing **in** makes the voltage rise, and potassium flowing **out** brings it back down.",
  "They shared the **1963 Nobel Prize** in Physiology or Medicine."]),
("The squid uses its giant nerve fibers to make its muscles contract all at once during **escape**, forcing out a jet of water. The same specialization that gives the squid a fast escape made the nerve impulse accessible to **direct measurement**.",
 ["Choosing the right animal made the discovery possible.",
  "Action potentials work the same basic way in neurons of every animal."]),
]

S[21] = [
("A **fixed action pattern** is a stereotyped, species-typical sequence of movements that, once triggered, tends to run to **completion** in nearly the same way every time. Essentially every member of the species performs it the same way.",
 ["A classic example is the way a **greylag goose** rolls a stray egg back into its nest.",
  "Once started, the goose keeps rolling even if the egg is removed."]),
("Fixed action patterns have **four typical properties**. They are performed **uniformly** each time, they are **shared** by most members of a species, they are more **complex** than a simple reflex, and once started they **resist interruption**.",
 ["A **reflex** is a simple, automatic response, such as a knee jerk.",
  "A fixed action pattern involves a coordinated sequence of many movements."]),
("Because fixed action patterns are so reliable and so widely shared, they became ideal subjects for **early ethologists**. A behavior that is **repeatable** is a behavior that can be measured and tested.",
 ["Lorenz and Tinbergen studied egg rolling in geese in **1938**.",
  "Fixed action patterns are a major topic later in the course."]),
]

S[22] = [
("**Computational neuroethology** uses computers to measure and compare patterns in animal movement. **Video tracking** follows chosen points on the body, such as the nose, joints and paws, across every frame of a recording.",
 ["Computers can analyze hours of video that would take people weeks to score by hand.",
  "Machine learning programs learn to find body parts from labeled examples."]),
("In a walking **dog**, the changing positions of the paws and joints give measurements of the **length** and **timing** of each step. A broad category such as \"walking\" can then be broken into a sequence of strides that differ slightly from one to the next.",
 ["Tracking reveals movements too fast or subtle for the eye.",
  "The same methods work on mice, flies, fish and birds."]),
("The resulting movement record can be lined up with recordings of **nervous system activity**. Accurate tracking depends on identifying each body part reliably, especially when one leg hides another.",
 ["Researchers check the computer's work against labels made by people.",
  "Precise movement data link behavior directly to the brain."]),
]

S[23] = [
("A **sign stimulus** is a specific, often simple feature of the environment that can trigger a fixed action pattern **on its own**, even when the rest of the stimulus is missing or artificial. Animals often respond to just a few key features of an object.",
 ["Responding to simple features allows animals to react quickly and reliably.",
  "A sign stimulus can be a color, a shape, a sound, a smell or an electric signal."]),
("When a sign stimulus is produced by a member of the **same species** to trigger a response in another individual, it is called a **releaser**. Its evolved function is to **release** a particular behavior in the receiver.",
 ["Courtship colors and calls are common releasers.",
  "An **electric eel** strikes at objects that conduct electricity like living prey, whatever they look like."]),
("The discovery that an **isolated feature** can trigger behavior led to a powerful method: building **simple models** that change one feature at a time. Models revealed exactly which feature an animal was responding to.",
 ["Tinbergen used wooden and clay models of fish and birds.",
  "Model experiments remain a basic tool in behavior research."]),
]

S[24] = [
("Tinbergen's studies of the **three-spined stickleback** showed that the **red belly** of a breeding male is a sign stimulus for **aggression** in rival males. Breeding males defend territories around their nests.",
 ["Male sticklebacks develop red bellies and blue eyes in the breeding season.",
  "They build nests and care for the eggs."]),
("Crude models that carried a **red underside** reliably provoked threat displays and attacks from resident males. Realistic, detailed models **without red** drew far weaker responses.",
 ["The male's attack depended on **color**, not on how fish-like the model looked.",
  "Simple models let Tinbergen test one feature at a time."]),
("Tinbergen reported that males in his aquarium would rush at the glass whenever a **red mail van** passed by outside the window. The story shows how strongly a single feature can trigger behavior, even from an unexpected source.",
 ["Modern researchers still study how sticklebacks respond to intruders.",
  "Sticklebacks and sign stimuli return in detail later in the course."]),
]

S[25] = [
("Newly hatched **herring gull** chicks peck at the tip of a parent's bill to beg for food. Tinbergen showed that this pecking is triggered by the small **red spot** near the tip of the adult's yellow bill.",
 ["The parent responds to pecking by bringing up food for the chick.",
  "Pecking at the spot is one of the first things a chick does."]),
("Model bills carrying a red spot drew much more pecking than identical models **without** a spot. The red spot itself, rather than the overall shape or color of the bill, was the key **sign stimulus**.",
 ["Tinbergen and **Albert Perdeck** tested many painted cardboard models in **1950**.",
  "The **contrast** between the spot and the bill mattered most."]),
("Chicks pecked readily at very simple models that looked little like a gull's head, such as a **plain stick** with a contrasting spot near its tip. Recognition depended on an **isolated feature** rather than on overall appearance.",
 ["A chick needs no experience to respond to the spot.",
  "Simple features allow young animals to respond correctly from birth."]),
]

S[26] = [
("Tinbergen and his colleagues found that some **artificial** models drew **stronger** responses than the real thing. A thin **red rod** with **white bands** near its tip drew more pecking from gull chicks than a real gull's bill.",
 ["The rod exaggerated the features chicks respond to: a long, thin, contrasting tip.",
  "The chicks preferred the exaggeration to the natural stimulus."]),
("A stimulus exaggerated beyond anything found in nature that draws a **stronger** response than the natural stimulus is called a **supernormal stimulus**. Oystercatchers, for example, try to incubate artificial eggs far larger than their own.",
 ["Some birds prefer giant model eggs to their real eggs.",
  "Cuckoo chicks with huge gaping mouths may act as supernormal stimuli for their foster parents."]),
("Supernormal stimuli show that an animal's response follows a **simple rule** keyed to a few features. The nervous system evolved to respond to the **natural range** of stimuli and keeps responding more strongly as those features are exaggerated.",
 ["Animals rarely meet exaggerated stimuli in nature.",
  "Supernormal stimuli reveal the rules a nervous system uses."]),
]

S[27] = [
("Female **digger wasps** dig nest burrows scattered across open, sandy ground, and each female must find her own burrow among many others that look alike. Tinbergen studied how they do this in a classic series of **field experiments**.",
 ["Digger wasps catch insects to feed their young in the burrows.",
  "The European **beewolf** hunts honeybees."]),
("Tinbergen placed a ring of **pinecones** around a wasp's burrow entrance while she was inside. After she flew off to hunt, he moved the ring a short distance away, leaving the burrow itself untouched.",
 ["Before leaving, a wasp circles above the nest to learn its surroundings.",
  "These circling flights are called **orientation flights**."]),
("Returning wasps searched **inside the moved ring** rather than at the real burrow entrance. The wasps had learned the surrounding **visual landmarks** and used them to find their nests.",
 ["Wasp navigation and visual memory are a major topic later in the course.",
  "Insects can store detailed visual memories with very small brains."]),
]

S[28] = [
("In **1961**, the evolutionary biologist **Ernst Mayr** argued that biology contains two distinct kinds of **explanation**. Each answers a different question about the same trait or behavior.",
 ["Mayr was one of the leading evolutionary biologists of the twentieth century.",
  "His paper was titled \"Cause and Effect in Biology.\""]),
("Mayr described **proximate** questions as asking **how** a structure or behavior works in the moment. He described **ultimate** questions as asking **why** organisms came to be the way they are, through evolution.",
 ["A peacock's feathers can be explained by how they grow and shimmer.",
  "They can also be explained by how sexual selection favored them over many generations."]),
("The distinction between **proximate** and **ultimate** explanations became one of the organizing ideas of modern biology. It is the framework that **Tinbergen** expanded two years later.",
 ["Both kinds of explanation can be true at the same time.",
  "Neither one replaces the other."]),
]

S[29] = [
("Mayr called the study of proximate mechanisms \"**functional biology**,\" a label that has caused confusion over the years. In everyday biology, the **function** of a trait usually means its adaptive benefit, which is an **ultimate** question.",
 ["The same word can mean different things in different fields.",
  "Clear terms help scientists avoid talking past one another."]),
("Mayr used the word \"**ultimate**\" to cover two ideas at once: a trait's **evolutionary history** and its **adaptive function**. These ideas are related but can be studied separately.",
 ["Evolutionary history asks how a trait arose from ancestral forms.",
  "Adaptive function asks how the trait helps an animal survive and reproduce."]),
("**Function** is a **consequence** of a trait rather than its cause: a trait must already exist before it can provide a benefit. For this reason, many biologists prefer the phrase \"**evolutionary explanation**\" to \"ultimate cause.\"",
 ["Darwin's drawings of a dog's postures can be explained in all these ways.",
  "Separating the ideas makes each question easier to answer."]),
]

S[30] = [
("In **1963**, Niko Tinbergen published \"**On Aims and Methods of Ethology**\" in the journal *Zeitschrift für Tierpsychologie*. It is one of the founding texts of ethology as a formal science.",
 ["The paper was written in honor of **Konrad Lorenz's** sixtieth birthday.",
  "It is still among the most cited papers in behavioral biology."]),
("Tinbergen argued that a complete understanding of any behavior requires explanation at **four** distinct, **complementary** levels. A single type of explanation can never tell the whole story.",
 ["A male **zebra finch's** song can be explained in all four ways.",
  "Each level answers a different question."]),
("Tinbergen built on **Mayr's** proximate–ultimate distinction and split each category into **two** more precise questions. The result is the four-part framework known as **Tinbergen's four questions**.",
 ["The proximate questions concern **mechanism** and **development**.",
  "The ultimate questions concern **function** and **evolution**."]),
]

S[31] = [
("Tinbergen called his four levels of explanation the \"**four major problems of biology**\": **causation**, **ontogeny**, **survival value** and **evolution**. In modern language they are usually called **mechanism**, **development**, **function** and **phylogeny**.",
 ["**Ontogeny** means development over an individual's life.",
  "**Phylogeny** means evolutionary history."]),
("**Causation**, or mechanism, asks how the behavior works right now: which **stimuli**, **neural circuits**, **hormones** and **muscles** produce it. **Ontogeny** asks how the behavior develops over an individual's lifetime through growth, experience and learning.",
 ["A **peacock spider** courts by raising a colorful fan and waving its legs.",
  "Each question can be asked about the spider's display."]),
("**Survival value**, or function, asks how the behavior helps the individual **survive and reproduce**. **Evolution**, or phylogeny, asks how the behavior arose and changed over the history of the species and its ancestors.",
 ["All four questions can be asked about any behavior.",
  "A complete explanation answers all four."]),
]

S[32] = [
("The four questions divide into **two pairs**. **Causation** and **ontogeny** are **proximate** questions: both concern the **individual** animal over a **short** time, from the moment-to-moment mechanism to development across one lifetime.",
 ["Proximate questions ask **how** a behavior works.",
  "They can be studied in a single animal."]),
("**Phylogeny** and **function** are **ultimate**, or evolutionary, questions: both concern the history and benefits of a trait over **evolutionary time**, far beyond any single lifetime. They explain **why** a behavior exists in a species.",
 ["Ultimate questions are studied by comparing species and measuring survival and reproduction.",
  "They concern populations rather than individuals."]),
("A single behavior therefore has **four** separate, equally valid answers to the question \"why does the animal do this?\" Keeping the four answers apart is essential, because a mechanism and an evolutionary history explain different things.",
 ["The framework can be drawn as a **two-by-two table**.",
  "One axis is proximate versus evolutionary, and the other is the present versus change over time."]),
]

S[33] = [
("The **causation** question asks what factors bring a behavior about: which **stimuli** are detected, which **neural circuits** process them, which **hormones** are active and which **muscles** carry out the movement. It traces a chain from **stimulus** to **nervous system** to **action**.",
 ["A **zebrafish larva** turns its eyes inward and flicks its tail when it sees prey.",
  "Even a moving dot on a screen can trigger this response."]),
("Causation is the question most directly answered by **neurophysiology**, the study of how the nervous system works. It is the question neuroethology is most naturally built to address.",
 ["Neuroethologists record neural activity while animals behave.",
  "They also change neural activity to test cause and effect."]),
("Fully answering the causation question, even for a simple behavior, requires several **levels** of analysis at once. These include the **sense organs**, the **central circuits** that combine their signals and the animal's **physiological state** at that moment.",
 ["Physiological state includes hunger, stress and hormone levels.",
  "The same stimulus can produce different responses in different states."]),
]

S[34] = [
("The response an animal makes to a stimulus depends partly on its **internal state**. A moving object of a certain size can draw an **approach** from a hungry animal and little interest, or even **withdrawal**, from a recently fed one.",
 ["Internal states include hunger, thirst, fear and readiness to mate.",
  "These states are called **motivation**."]),
("In larval **zebrafish**, **hunger** increases the chance that a fish will approach potential prey. It also changes the responses of neurons in a **visual** region of the brain.",
 ["Hungry larvae are more likely to treat small objects as prey.",
  "Fed larvae are more cautious."]),
("A change in motivation can therefore affect how the brain **processes sensory information** before the animal even begins to move. Motivation shapes perception as well as action.",
 ["Young **cichlids** show the sequence of movements that follows prey detection in another fish species.",
  "Some cichlid larvae can even swim **backward** while hunting."]),
]

S[35] = [
("For the **stickleback**, the causation question asks which **visual receptors** detect the red belly, how the brain **processes** that signal and which circuit drives the attack that follows. For the **gull chick**, it asks how the visual system picks out the red spot and turns it into an aimed **peck**.",
 ["Each behavior can be traced from sense organ to brain to muscle.",
  "Neuroethology aims to describe every step of that chain."]),
("Causal explanations draw on several kinds of mechanism. These include **brain regions** and **circuits**, **hormones** that change an animal's physiological state and its readiness to act, and **pheromones**, chemical signals that pass between members of the same species.",
 ["**Testosterone** is linked to increased aggression in many species.",
  "Pheromones guide mating and trail following in insects."]),
("Modern tools allow scientists to test causation directly by changing **neural activity**. In one experiment, light was used to activate **touch-sensing neurons** in the legs of a walking fly, and the fly turned away as if it had been touched.",
 ["Using light to control selected neurons is called **optogenetics**.",
  "Changing a neuron's activity tests whether it causes a behavior."]),
]

S[36] = [
("A **hormone** is a chemical messenger that travels through the blood and acts on cells that have the right **receptors**. Hormones can change how likely an animal is to perform a behavior in a particular social or reproductive setting.",
 ["Hormones are produced by glands such as the gonads and the adrenal glands.",
  "Their effects can last from minutes to months."]),
("In male **canaries**, the hormone **testosterone** influences how often a bird **sings**. Male canaries sing most during the breeding season, when testosterone levels are high.",
 ["Testosterone acts on several brain regions that control song.",
  "Canaries can learn new song elements each year."]),
("Scientists can separate the processes that affect the **tendency to sing** from those that shape the **structure** of the song. Testosterone acting in one brain area increases how often a canary sings, while its action in a song-control area improves the quality of the song.",
 ["How often a bird sings and how well it sings are different measures of behavior.",
  "Each can depend on a different site of hormone action in the brain."]),
]

S[37] = [
("The **ontogeny** question asks how a behavior comes into being and changes over an individual's **life**. Is it present in full form from birth, does it mature gradually, and how much is it shaped by **learning** and **experience**?",
 ["Young **greylag goslings** follow their mother from the first hours of life.",
  "Their following behavior changes as they grow."]),
("Answering the ontogeny question usually requires following animals **over time**. Scientists compare how a behavior appears in young, inexperienced animals with how it appears after they mature or gain experience.",
 ["Studies that follow the same animals over time are called **longitudinal** studies.",
  "Some behaviors need **practice** before they are performed well."]),
("Ontogeny is different from **evolutionary history**. It concerns change **within one lifetime**, through growth, hormonal maturation and learning, rather than change across **generations**.",
 ["Genes and experience work together during development.",
  "Sensitive periods are times when experience has an especially strong effect."]),
]

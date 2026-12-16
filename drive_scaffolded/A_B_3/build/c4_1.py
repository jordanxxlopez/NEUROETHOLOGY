# Lecture 3 Version 4, slides 2-21 (cockroach escape: behavior, cerci, afferents, giant interneurons).
S = {}

S[2] = [
("An approaching predator **pushes air ahead of its body** before it makes contact with its prey. The American cockroach, *Periplaneta americana*, answers such air currents with an **escape response**: a rapid turn away from the source followed by running.",
 ["**Camhi and colleagues** filmed attacks by the toad *Bufo marinus* and measured the air moving near the cockroach.",
  "Cockroach movement often began **before the toad's tongue** emerged."]),
("The detectors for this airflow sit on the **cerci**, a pair of appendages at the rear of the abdomen. Each cercus carries **wind-sensitive hairs** whose sensory neurons send their axons into the abdominal nerve cord.",
 ["A cercus points backward and outward, so the two cerci sample air arriving from **both sides** and from behind.",
  "Cockroaches can distinguish currents from the **left and right** and turn away from the source."]),
("The cockroach escape system is one of the best-understood **sensorimotor circuits** in any animal. A small set of identified neurons links the hairs on the cerci to the legs, and each neuron can be **recorded and manipulated** in the living animal.",
 ["The same few cells can be found and named in **every individual**.",
  "This makes it possible to ask how a **specific neuron** contributes to a specific behavior."]),
]

S[3] = [
("**Camhi and Tom** delivered controlled **wind puffs** to adult cockroaches standing on a flat surface, varying the angle of the puff around the body. **High-speed film** separated the first rotation of the body from the running that followed.",
 ["The puff reached the cerci at about **2 m/s**.",
  "Wind direction was defined relative to the animal's **body axis** at the moment of stimulation."]),
("The **initial turn** generally carried the body **away from the wind source**. The size of that turn depended on the angle of the puff, so the first movement already encodes the **direction of the threat**.",
 ["Wind from the front drew a large turn, and wind from behind a smaller one, because a smaller rotation already points the animal away."]),
("After the turn the cockroach **runs**, and its path can include **reversals** and further changes in direction. The turn and the run are distinct phases of escape with different degrees of **stereotypy**.",
 ["The turn is fast and closely tied to wind direction.",
  "The running phase is **more variable** and can continue for many body lengths."]),
]

S[4] = [
("During filmed **toad attacks**, the cockroach usually began escaping with a **rapid pivot** away from the approaching predator. The relation between the toad's position and the first turn matched the relation found with **laboratory wind puffs**.",
 ["Camhi and colleagues measured the **toad's angle** relative to the cockroach and the animal's first body rotation.",
  "A toad strikes with its **sticky tongue**, so escape must begin before the tongue reaches the prey."]),
("The pivot comes from the **legs pushing in different directions** while the body stays in place. A cockroach rotates nearly on the spot before it begins to run.",
 ["A **pivot** points the body away from the threat within a fraction of a second.",
  "Only after the pivot does the animal **accelerate** away."]),
("Agreement between natural attacks and controlled puffs ties the **laboratory response** to **predator avoidance**. The same directional rule governs both, so the wind stimulus captures what matters in a real encounter.",
 ["Toads hunt cockroaches at night, when **vision** is of little help to the prey.",
  "Airflow gives the cockroach a warning that works **in darkness**."]),
]

S[5] = [
("Camhi and colleagues covered the cerci with **wax** to stop the sensory hairs from moving. These cockroaches **escaped toad attacks far less often** than untreated animals.",
 ["The wax left the cerci in place but **immobilized** the hairs on them.",
  "Treated animals were often **captured** before they moved."]),
("Wax placed on an abdominal **sternite**, one of the plates of the body's underside, did **not** reduce escape. The loss of escape therefore came from **silencing the cercal hairs**, not from handling or the wax itself.",
 ["A control treatment of this kind repeats the procedure on a **neighboring structure** that is irrelevant to the response."]),
("The **cercal hairs** are the main early warning system against toads. Without them, the cockroach loses the head start that airflow normally gives it.",
 ["Escape that begins **too late** fails against a fast tongue strike.",
  "Other senses, such as **vision** and **vibration**, could not make up for the missing hairs during an attack."]),
]

S[6] = [
("Airflow recorded during a toad's approach **rose before the tongue emerged**. Cockroaches began moving, on average, about **17 ms before** the tongue appeared.",
 ["The toad's body and head push air forward as it **lunges**.",
  "That air reaches the cockroach ahead of any contact."]),
("Controlled puffs showed a delay of about **58 ms** from wind arrival to the first movement. Combining the two numbers, Camhi and colleagues estimated that a useful airflow signal arrives roughly **75 ms before** the tongue strike.",
 ["A **latency** is the delay between a stimulus and the response it causes.",
  "That latency includes sensing, conduction along the nerve cord, and activation of the **leg muscles**."]),
("Restrained cockroaches responded to air moving at only about **0.003 m/s**, a few millimeters per second. Such **sensitivity** lets the animal detect the faint current a predator produces early in its approach.",
 ["A current this slow is far below anything a person could feel on the skin."]),
]

S[7] = [
("A body moving through air **displaces the air in front of it**, so a current spreads ahead of an approaching predator. **Filiform hairs** are long and light, and the **drag** of even a faint current deflects them.",
 ["In *P. americana* these hairs are about **0.7 mm** long.",
  "**Longer hairs** respond best to wind **velocity**, and **shorter hairs** to wind **acceleration**."]),
("The **acceleration** component of a puff, its sudden build-up, is what initiates the escape turn. **Phasic** interneurons with the **largest axons** fire at high rates to that acceleration and activate the thoracic motor regions.",
 ["A **phasic** neuron fires mainly at the onset of a stimulus.",
  "A gust that builds **suddenly** is a stronger trigger than a steady breeze of similar speed."]),
("**Tonic** interneurons with **smaller axons** respond to the steady **velocity** of the wind. They are thought to guide the **running phase** that follows the turn and to supply wind information during **flight**.",
 ["A **tonic** neuron keeps firing for as long as the stimulus lasts.",
  "An accelerating flow, such as the air pushed by a lunging toad, engages the **phasic** pathway that starts escape."]),
]

S[8] = [
("The earliest escape turn depends on **different movements of the two hind legs**. **Protraction** moves a leg forward relative to the body, and **retraction** moves it backward.",
 ["A foot held on the ground can also act as a **pivot** around which the body rotates."]),
("For wind arriving near the **front** on the same side as a hind leg, that leg usually **retracted**. Wind from farther **behind** on that side favored **protraction** of the same leg.",
 ["On the opposite side, wind from behind often left the foot **planted** as the body rotated.",
  "Each wind angle therefore produces its own **combination** of leg movements."]),
("These combinations appear at the **very start** of the response. The nervous system translates wind direction into a **coordinated motor pattern** across the legs rather than a uniform increase in speed.",
 ["The legs on the two sides push in **opposite directions**, which turns the body like a vehicle with tracks running in reverse.",
  "The **middle and front legs** also contribute to the rotation."]),
]

S[9] = [
("A **filiform hair** is a slender sensory hair that air movement deflects. Each hair is served by a single **receptor neuron** at its base, whose **axon** carries impulses to the **terminal abdominal ganglion**, a cluster of neurons at the rear of the nerve cord.",
 ["A **synapse** is the contact through which one neuron influences another.",
  "Inside the terminal ganglion, the hair axons make synapses onto **wind-sensitive interneurons**."]),
("The wind-sensitive hairs are concentrated on the **ventral surface** of each cercus. Camhi and Tom covered that surface with an adhesive and **abolished** detectable turns to their wind puffs.",
 ["Covering the **dorsal**, or upper, surface left directional responses largely **intact**.",
  "An adult *P. americana* cercus carries about **200 filiform hairs** spread over 18 segments."]),
("The hair field grows as the animal develops. A young **second-instar** nymph has only a **few hairs** on each cercus, yet it already performs organized escape.",
 ["An **instar** is a developmental stage between two molts.",
  "New hairs are added at each molt, and each hair keeps its own **identified** sensory neuron."]),
]

S[10] = [
("Covering different surfaces of the cercus has **different effects**. The **ventral** hairs detect the airflow, so covering the upper surface leaves most of the sensory field exposed.",
 ["Camhi and Tom compared the two coverings using the **same wind puffs**."]),
("**Ventral covering** eliminated detectable responses across all wind directions tested. **Dorsally covered** cockroaches still turned in relation to the angle of the puff.",
 ["The adhesive itself therefore did not abolish escape.",
  "Escape depends on the **exposed ventral hair field**."]),
("The ventral hair field is the **entry point** of the wind pathway. Everything the escape circuit knows about wind direction begins with deflection of these hairs.",
 ["Hairs on the ventral side face the ground and the air close to it, where a **ground predator** such as a toad pushes its current.",
  "Each hair's position on the cercus also contributes to the **directional information** it carries."]),
]

S[11] = [
("Camhi and Tom **rotated the cerci** while keeping the wind source fixed. The hair field then sampled the airflow at a **different angle** from its usual one.",
 ["The two cerci were rotated by **different amounts**, so the shift was not a perfectly rigid turn of the whole detector."]),
("**Clockwise** rotation of the cerci shifted the relation between wind direction and turning by about **65°**. The cockroach still escaped, but in a direction that matched where the rotated cerci reported the wind.",
 ["The **geometry** of the receptors determines the direction of the turn.",
  "It does more than decide **whether** an escape begins."]),
("Direction is therefore read from the **pattern of activity** across the hair field. The nervous system assumes each hair sits in its normal orientation, so moving the cerci **misleads** the circuit about where the wind came from.",
 ["Errors caused by rotation reveal that the cerci carry a **directional code**.",
  "That code is passed on to the interneurons that drive escape."]),
]

S[12] = [
("A filiform hair sits in a **socket** that lets it swing more easily along one axis than along others. Deflection along that axis stretches the **dendrite** of the receptor neuron at its base, opening **mechanically gated ion channels** and producing spikes.",
 ["Each receptor therefore fires best to wind blowing along its hair's **plane of movement**.",
  "Wind from the opposite direction along the same axis **inhibits** the receptor."]),
("Hairs on a cercus have their planes of movement oriented in **different directions**, so any one puff activates a **characteristic subset** of receptors. Each cercus also responds more strongly to wind from its **own side**.",
 ["In uninjured cockroaches, the left cercal nerve responded about **39%** more strongly to puffs from the left than from the right.",
  "The two cerci thus give **complementary views** of the same current."]),
("The nervous system reads direction from **which hairs are active**. Rotating the cerci keeps that reading rule but changes which hairs a given wind activates, so the animal turns as if the wind came from a **shifted direction**.",
 ["The hair's **mechanics** set its direction preference before any neuron is involved."]),
]

S[13] = [
("An **afferent** is a neuron that carries sensory information toward the central nervous system. **Olsen and Triblehorn** recorded the combined activity of filiform afferents in the **cercal nerves** of three cockroach species.",
 ["The species were *P. americana*, the death's-head cockroach *Blaberus craniifer*, and the Madagascar hissing cockroach *Gromphadorhina portentosa*.",
  "These species differ in whether wind evokes **escape** and whether they can **fly**."]),
("An **extracellular electrode** on the nerve picks up the summed activity of many axons. Averaging **60 responses** to each puff reveals the activity that recurs on every presentation.",
 ["**Asynchronous** activity cancels out in the average, while **synchronous** activity forms peaks.",
  "The averaged signal is called a **cercogram**."]),
("Wind puffs lasted **250 ms**, and each of **eight velocities** was presented in random order. A **baffle** and a gap in the tubing kept vibration from the valve away from the preparation.",
 ["A tube packed with **coffee stirrers** smoothed the airflow into a steady stream.",
  "A **zero-wind** condition measured spontaneous activity and any response to the valve itself."]),
]

S[14] = [
("Olsen and Triblehorn varied wind speed from about **1 to 250 cm/s**. The **stimulus–response curve** describes how the size of the neural response changes as stimulus strength rises.",
 ["Afferent responses generally **grew** with wind velocity in all three species."]),
("The analysis separated the **first 100 ms** of each puff from the **following 150 ms**. The onset response carries the **acceleration** of the wind, which starts escape, while the later window carries its steady **velocity**.",
 ["During the later window all three species encoded velocity similarly up to about **200 cm/s**.",
  "Their **dynamic ranges** in that window were 86 to 101 cm/s."]),
("*B. craniifer* showed a **larger dynamic range** during the first 100 ms and greater sensitivity below **180 cm/s**. The **dynamic range** is the span of wind speeds over which the response keeps changing.",
 ["A rising population signal can come from more receptors responding, more spikes per receptor, or **tighter timing** among them.",
  "All three contribute to how strongly the next stage is driven."]),
]

S[15] = [
("The averaged afferent response has a **structured shape** with distinct peaks. A **first positive peak** marks the wind reaching the cerci, and at higher speeds a **second positive peak** follows.",
 ["The second peak appeared at **51 to 70 cm/s** in *P. americana* and at **71 to 90 cm/s** in the other two species.",
  "The gap between the two peaks **shortened** as wind speed rose."]),
("In *B. craniifer* the second peak was **larger** than the first in 41 of 42 responses, often **two to four times** larger. In *P. americana* the first peak was larger or equal in 34 of 42.",
 ["*G. portentosa* had two peaks of similar, **smaller** size."]),
("Olsen and Triblehorn propose that the large second peak in *B. craniifer* reflects **more synchronous** firing among its afferents. **Synchrony** means that many neurons fire at nearly the same moments.",
 ["The second peak may mark the wind reaching its **peak velocity**.",
  "Its timing tracked wind acceleration, which reaches peak velocity **sooner** in faster puffs."]),
]

S[16] = [
("Each spike arriving at a synapse produces a brief **postsynaptic potential** that decays within milliseconds. Potentials arriving close together add before they decay, a process called **temporal summation**.",
 ["Widely spaced potentials largely **decay independently**."]),
("Many afferents **converging** on one interneuron combine the same way across cells. When they fire **in synchrony**, their potentials coincide and are more likely to carry the interneuron past **threshold**.",
 ["The same number of spikes spread out in time has a **weaker** effect.",
  "Olsen and Triblehorn list **afferent number**, **spikes per afferent** and **synchrony** as the three features that set interneuron activation."]),
("Synchrony gives a species with **fewer hairs** a way to drive its interneurons strongly. The large second afferent peak in *B. craniifer* coincided with **longer-lasting high firing** in its interneuron population.",
 ["Synapses between afferents and interneurons can also **facilitate** or **depress** with use.",
  "That change is controlled by **nitric oxide**, a retrograde signal sent back from the interneuron."]),
]

S[17] = [
("The three species differ sharply in **cercal organization**. *P. americana* has about **200** filiform hairs per cercus, *B. craniifer* about **60**, and *G. portentosa* about **20**.",
 ["*P. americana* cerci are long relative to its body, about **19%** of body length.",
  "In the two larger species, the cerci are about **9%** and **3%** of body length."]),
("*G. portentosa* produced the **weakest** afferent responses, matching its small hair population. *B. craniifer*, with less than a third as many hairs, produced responses that **matched or exceeded** those of *P. americana*.",
 ["Up to **140 cm/s**, the onset responses of *B. craniifer* and *P. americana* were similar.",
  "In the later 150 ms, *B. craniifer* responded **more strongly**."]),
("A sensory signal's strength depends on **each receptor's output** as well as on how many receptors there are. More spikes per afferent and **greater synchrony** can make up for a smaller hair population.",
 ["*B. craniifer* can **fly**, and cercal wind signals help maintain flight.",
  "*G. portentosa* **lacks wings** entirely."]),
]

S[18] = [
("A sensory pathway can act as an **on/off switch**, signaling only that a stimulus crossed a threshold, or as a **dimmer**, grading its output over many intensities. The **dynamic range** reveals which job a pathway does.",
 ["A narrow range means the response **saturates** quickly.",
  "A wide range means the response keeps tracking intensity across many values."]),
("**McGorry and colleagues** found that the two species with **strong terrestrial escape**, *P. americana* and the German cockroach *Blattella germanica*, had the **narrowest** interneuron dynamic range at wind onset. Their ranges were about **31 and 24 cm/s**, roughly half the 55 to 56 cm/s of the other two species.",
 ["Interneuron firing in the escaping species peaked at **600 to 700 spikes/s** within 25 ms of wind onset.",
  "For starting an escape, **knowing that** a sudden gust occurred matters more than knowing its exact speed."]),
("During the **later 150 ms**, *P. americana* interneurons barely encoded wind speed at all, with a dynamic range of about **3 cm/s**. *B. germanica* and *G. portentosa* kept encoding velocity over a wider range.",
 ["In *B. germanica* the response rose **linearly** with wind speed and never plateaued in the range tested.",
  "Steady airflow carries different information, such as the **self-generated wind** of flight."]),
]

S[19] = [
("The **terminal abdominal ganglion** is a cluster of neuron cell bodies and connections at the rear of the **ventral nerve cord**. Cercal sensory axons enter it and contact **wind-sensitive interneurons** there.",
 ["An **interneuron** connects neurons within the nervous system rather than serving a receptor or muscle directly.",
  "All synapses between cercal afferents and giant interneurons lie in this ganglion."]),
("The afferents connect to the interneurons **monosynaptically**, through a single synapse. Each filiform receptor projects to **several interneurons** with similar properties, which preserves information about **direction, velocity and acceleration**.",
 ["The synapses from one receptor onto different interneurons can differ in **efficacy**, the strength of their effect.",
  "Sensory neurons from each cercus contact interneurons on **both sides** of the ganglion."]),
("An interneuron's output also depends on its own **membrane properties**. Interneurons are classed as **phasic**, **tonic** or **phasic-tonic** by how their firing changes during a steady stimulus.",
 ["**Spike-rate adaptation**, a decline in firing during a lasting stimulus, may depend on **sodium- or calcium-activated potassium channels**.",
  "Olsen and Triblehorn found that transfer at this first synapse was similar in *P. americana* and *G. portentosa* but **different** in *B. craniifer*."]),
]

S[20] = [
("A **giant interneuron**, or GI, has a large **axon** that carries activity forward through the abdominal nerve cord. Its **dendrites** receive cercal input in the terminal ganglion, and its axon carries spikes away toward the thorax.",
 ["**Dendrites** receive and combine incoming signals.",
  "The **axon** carries propagated impulses away from that input region."]),
("An **action potential**, or spike, is a brief electrical impulse that travels along the axon. GI spikes reach the **thoracic ganglia**, which contain the premotor and motor circuits of the legs.",
 ["A **premotor** neuron influences motor neurons.",
  "**Motor neurons** send axons to the muscles and drive their contraction."]),
("In *P. americana* the largest nine axons of the abdominal connective, many of them wind-sensitive interneurons, take up as much as **31%** of its cross-section. The giants with the widest axons run in the **ventral intermediate tract**.",
 ["Smaller wind-sensitive interneurons run in the **dorsal intermediate tract**.",
  "The dorsal tract carries the **tonic** pathway that supplies wind information to the flight **central pattern generator**."]),
]

S[21] = [
("A spike travels by spreading current ahead of itself inside the axon until neighboring membrane reaches **threshold**. Internal resistance falls as the axon **widens**, so current spreads farther and **conduction speed** rises with diameter.",
 ["Insect giant axons lack **myelin**, so diameter is their main route to speed."]),
("Giant interneurons gain speed this way along the long path from the terminal ganglion to the **thoracic motor circuits**. Their size also makes them easy to identify, because **extracellular spike amplitude** grows with axon diameter.",
 ["Recordings can therefore link the **largest units** to the **phasic** interneurons that start escape.",
  "In McGorry's recordings, the two largest units in every species responded **phasically**."]),
("The giants are one link in a **short chain**: one synapse from receptor to giant, a fast ascending axon, then premotor and motor neurons. That chain brings the first leg movement within **tens of milliseconds** of the air current's arrival.",
 ["A short chain with few synapses minimizes **synaptic delay**, which adds roughly a millisecond at each connection."]),
]

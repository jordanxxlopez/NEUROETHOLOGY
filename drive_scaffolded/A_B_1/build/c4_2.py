# Lecture 1 Version 4, slides 17-30.
S = {}

S[17] = [
("Two models describe how distant and nearby cues share the work of homing. In a **sequential model**, the distant scene guides the wasp into the nest area, and local landmarks then take over for the final approach.",
 ["In a **simultaneous model**, both kinds of cue belong to **one stored scene** that must match as a whole.",
  "The two models make **opposite predictions** when the distant scene is hidden."]),
("The wasps' behavior matches the **simultaneous model**. With the far scene blocked, every tested wasp still reached the nest area, yet **none** used the learned cubes standing in plain view.",
 ["Cormons and Zeil take this as support for an earlier proposal, made for a related digger wasp, that homing wasps use distant and local cues **at the same time**."]),
("Observations after **heavy rain** fit the same picture. Rain pits the sand and destroys local features around nests, while the **distant scene** stays unchanged.",
 ["After rain, wasps dig persistently over a **broad area** defined by the distant cues and find the burrow by **trial and error**.",
  "Distant cues narrow the search to a **region**, and local cues within an intact scene narrow it to a **point**."]),
]

S[18] = [
("A wasp could in principle find its nest by **smell, touch, sound or sight**. Earlier researchers proposed that wasps feel the **looser sand** over a burrow or smell the nest itself.",
 ["A wasp might also sense **airflow** from the tunnel, or **echoes** of its own wingbeats over the hollow burrow."]),
("Cormons and Zeil covered nests with **plexiglass, paper, cloth and frames**. These covers hid **sand relief**, the small variations in surface shape around a nest, along with odors, sound and vibration.",
 ["Under every cover, wasps still searched **within a few centimeters** of the entrance.",
  "Covers raised **0.3 cm and 0.6 cm** above the sand gave the same accurate search."]),
("The visible surroundings supply **all the information** the wasp needs for the final approach. Smell, touch and sound play **no measurable part** in pinpointing the entrance.",
 ["Wasps and bees have large **compound eyes** with wide fields of view. These eyes capture almost the whole scene at once, which suits navigation by **remembered views**."]),
]

S[19] = [
("A transparent tray sealed over the nest removes **every nonvisual cue**. Cormons and Zeil placed an inverted tray, **5.9 × 5.9 cm** and **3.4 cm** high, over each hidden nest and pressed its walls into the sand.",
 ["The seal blocked **odor** and **air** escaping from the burrow.",
  "The **clear plastic** kept the whole visual scene available to the wasp."]),
("Returning wasps dug **over the entrance**, away from the tray's edges. The edges are where odor or air escaping from a burrow would be **strongest**.",
 ["A wasp guided by smell or airflow would have searched along the edges. Instead, the wasps centered their digging over the **sealed entrance**."]),
("**Sensory sufficiency** means that one source of information is enough to support a behavior. **Vision** suffices for the last centimeters of the wasp's homing journey.",
 ["The study's title states the finding directly: these digger wasps rely **exclusively on visual cues** when pinpointing their nest entrances.",
  "Over longer distances, many insects also steer by the **sun's position**, using it as a compass for the first part of the trip."]),
]

S[20] = [
("A cue is **necessary** if removing it abolishes a behavior, and **sufficient** if the behavior persists when it is the **only cue** available. The two properties are independent, so a cue can be necessary, sufficient, both or neither.",
 ["For the digger wasp, the **distant panorama** is necessary for using local landmarks.",
  "**Vision** as a whole is sufficient for the final approach to the nest."]),
("Hiding the distant scene **ended landmark use**, while blocking smell, sand relief, sound and airflow left accuracy **unchanged**. The wasp's nest finding therefore runs through its **eyes and visual memory**.",
 ["Burrow entrances in this species are **closed and camouflaged**, so the wasp must locate an entrance that shows no visible opening."]),
("Cormons and Zeil propose an **ultimate** reason for this **proximate** arrangement. A scent mark at the entrance could guide **parasites and predators** to the hidden brood, whereas a memorized view is **private information**.",
 ["Wind constantly shifts sand and would quickly **erase** chemical marks.",
  "Navigating by sight keeps the camouflaged nest **hidden** from enemies that hunt by smell."]),
]

S[21] = [
("A **level of analysis** is the scale at which a mechanism is described. Levels run from the **whole animal** through **circuits**, which are connected networks of neurons, to **single neurons** and down to the membrane of one cell.",
 ["Neuroethology moves between these levels, from a wasp searching the sand to the **electrical signals** in its neurons."]),
("At the level of the whole animal, the wasp's search is **precise and consistent**. Across many conditions, digging stayed centered near the burrow with errors of **a few centimeters**.",
 ["The spread of attempts was similar whether or not **smell and touch** were available.",
  "These numbers describe **what** the wasp's nervous system computes when it homes."]),
("Comparing a stored view with the current view is a **computation** carried out by the visual system. Neurons in the eyes and brain must **encode** the scene, **store** it, and **compare** it with each new image.",
 ["Every one of these steps depends on **electrical signals** traveling through neurons. The basis of those signals, the **nerve impulse**, was explained by Hodgkin and Huxley in 1952."]),
]

S[22] = [
("The **membrane potential** is the voltage difference across a cell membrane. At rest, the inside of a neuron is **negative** relative to the outside, typically by about **60 to 70 millivolts**.",
 ["Hodgkin and Huxley studied this voltage in the **squid giant axon**, a nerve fiber nearly **half a millimeter** wide that triggers the squid's escape jet.",
  "Its great width allowed them to thread a fine wire **inside a single living fiber**."]),
("**Conductance** measures how readily ions flow through a membrane pathway. Hodgkin and Huxley's **equivalent circuit** places the membrane's **capacitance**, its ability to store charge, alongside three conductances.",
 ["One conductance carries **sodium**, one carries **potassium**, and a small **leak** carries other ions, mostly chloride.",
  "The sodium and potassium conductances **change with voltage and time**, and those changes produce the nerve impulse."]),
("**Ion channels** are the membrane proteins through which ions cross. Each conductance in the circuit represents the combined activity of **thousands of channels** of one type.",
 ["Hodgkin and Huxley described these pathways before anyone could see them, and their protein structures were identified decades later. Their work earned the **1963 Nobel Prize** and remains the foundation for understanding neurons."]),
]

S[23] = [
("A **voltage clamp** holds the voltage across a membrane at a chosen value and measures the current needed to keep it there. Because the voltage stays fixed, every change in current reflects **channels opening or closing**.",
 ["Hodgkin and Huxley stepped the squid giant axon from its resting voltage to new fixed levels. Each step produced a pattern of current lasting **a few milliseconds**, and these records became the raw data for their model."]),
("Each voltage step produces **two currents** that arrive at different times. First, **sodium** rushes into the axon and carries an inward current; then **potassium** flows out and carries a slower outward current.",
 ["Because the two currents peak at different moments, each one can be followed **on its own**.",
  "The inward sodium current drives the **rising phase** of a spike, and the outward potassium current drives its **fall**."]),
("The experiments ran at about **4°C**. Cold slows the opening and closing of channels, which stretches each current over a longer time so its shape can be measured accurately.",
 ["The equations predicted the current at every voltage step from the **sodium, potassium and leak** conductances, and the predictions matched the recordings in **size and timing**. Currents were expressed per square centimeter of membrane, so axons of different sizes could be compared."]),
]

S[24] = [
("In a free membrane, voltage and current **drive each other** in a loop. A change in voltage opens or closes channels, the change in channels alters the current, and the new current shifts the voltage again.",
 ["During a natural spike, sodium conductance rises because voltage rises, and voltage rises because sodium conductance rises.",
  "A recording of a free spike captures the **combined result** of this loop."]),
("The voltage clamp **breaks this loop**. A **feedback amplifier** compares the membrane voltage with a chosen command value and injects whatever current cancels any difference.",
 ["A brief pulse first charges the membrane to its new voltage. After that pulse, the injected current equals the **ionic current** crossing the membrane."]),
("Holding voltage constant also fixes the **driving force** on each ion. The driving force is the distance between the membrane voltage and that ion's **equilibrium potential**.",
 ["At a constant voltage, any rise in current must come from **more open channels**, which is a rise in conductance.",
  "This relationship allowed Hodgkin and Huxley to convert current records into the **time course** of sodium and potassium conductance."]),
]

S[25] = [
("**Depolarization** makes the inside of the membrane less negative, and **repolarization** returns it toward rest. Hodgkin and Huxley tracked potassium conductance during a **25 mV** depolarization and after the voltage returned to rest.",
 ["The axon sat in seawater at **21°C** in which **choline** replaced sodium.",
  "With sodium gone, the recorded current was carried mainly by **potassium**."]),
("Potassium conductance rises after a **delay** and falls as soon as the membrane repolarizes. The rise follows an **S-shaped curve**, slow at first and then faster, while the fall is a smooth decline that begins at once.",
 ["The different shapes of rise and fall mean the conductance depends on the membrane's **recent history** as well as its present voltage."]),
("Hodgkin and Huxley captured this history with a **gating variable**, n, that rises and falls at rates set by voltage. They wrote potassium conductance as a maximum value multiplied by **n to the fourth power**.",
 ["Raising n to the fourth power produces the **delayed, S-shaped** rise.",
  "Decades later, potassium channels were found to be built from **four subunits**, each with its own voltage sensor."]),
]

S[26] = [
("Ions move through open channels down their **electrochemical gradient**, the combined push of **concentration** and **voltage**. Sodium is about **ten times** more concentrated outside a neuron than inside, while potassium is far more concentrated inside.",
 ["Open sodium channels allow sodium to flow **in**, which depolarizes the membrane.",
  "Open potassium channels allow potassium to flow **out**, which drives the membrane more negative."]),
("Each ion has an **equilibrium potential**, the voltage at which its electrical and concentration forces balance. Sodium's equilibrium potential is strongly **positive** and potassium's is **negative**, so they lie on opposite sides of rest.",
 ["The current through a set of channels grows with both the **number of open channels** and the **driving force** on the ion."]),
("**Ion pumps** maintain these gradients. The **sodium-potassium pump** uses energy from **ATP** to move sodium out of the cell and potassium in.",
 ["Its steady work keeps the gradients in place through **millions of impulses**.",
  "**Choline** is a positive ion that stays out of sodium channels, so replacing external sodium with choline removes the inward current while leaving the potassium gradient intact."]),
]

S[27] = [
("**Voltage dependence** means that the membrane potential controls how a channel behaves. Hodgkin and Huxley measured potassium conductance in **one squid axon** at about 6 to 7°C, using steps from **6 to 109 mV**.",
 ["Using a single axon meant every curve came from the **same membrane**.",
  "Each voltage step produced its own conductance curve, and the family of curves revealed how voltage **governs** the channels."]),
("Larger depolarizations open potassium channels **faster and more fully**. With small steps the conductance rose slowly to a low level, and with large steps it rose quickly to a high level.",
 ["Both the **speed** and the **size** of the response grew with the strength of depolarization."]),
("Charged parts of the channel protein serve as **voltage sensors**. When the voltage changes, these charged segments **move within the membrane** and pull the channel open.",
 ["One set of equations, with **rate constants** that depend on voltage, reproduced every curve Hodgkin and Huxley recorded.",
  "The same voltage-sensing design is found in **sodium and calcium channels**."]),
]

S[28] = [
("Sodium conductance rises rapidly and then **declines**, even while the membrane stays depolarized. This decline, called **inactivation**, shuts the sodium pathway while the voltage is still high.",
 ["Potassium conductance, by contrast, stays high for **as long as** the depolarization lasts.",
  "The rise and fall of sodium conductance appeared at **every voltage** Hodgkin and Huxley tested."]),
("Two processes with different speeds shape the sodium conductance. **Activation** is fast and opens the sodium pathway, while **inactivation** is slower and closes it again.",
 ["Hodgkin and Huxley modeled sodium conductance as an activation variable, **m**, raised to the **third power** and multiplied by an inactivation variable, **h**."]),
("Inactivation keeps the **sodium current brief**. In the channel protein, inactivation comes from a part of the protein that **swings in and blocks** the open pore.",
 ["Larger depolarizations speed **both** activation and inactivation, so the sodium current peaks and ends sooner.",
  "Inactivated channels must return to rest before they can open again, which affects how soon a neuron can **fire next**."]),
]

S[29] = [
("An **action potential** is a brief, regenerative reversal of membrane voltage. During a spike, the inside of the axon swings from about **−60 mV** to positive values and back within **a few milliseconds**.",
 ["Hodgkin and Huxley combined their sodium and potassium measurements with the membrane capacitance to **calculate** this response.",
  "Their calculated spikes matched recorded spikes in **shape and timing**, the first quantitative account of the nerve impulse."]),
("The model reproduced the **threshold** for firing. At 6°C, a calculated starting depolarization of **6 mV** decayed back toward rest, while **7 mV** produced a full spike.",
 ["Larger stimuli produced spikes after **shorter delays**.",
  "Above threshold, spikes started by different stimuli **converged** on nearly the same shape."]),
("**Regeneration** means that a voltage change recruits processes that amplify that same change. Once regeneration begins, the size and shape of the spike depend on the **membrane** rather than on the stimulus.",
 ["This makes the action potential an **all-or-none** event, the same size each time a given axon fires. All-or-none spikes allow signals to travel **long distances** without fading."]),
]

S[30] = [
("A spike begins when a small depolarization opens some **sodium channels** and the entering sodium depolarizes the membrane further. That extra depolarization opens still more sodium channels.",
 ["This **positive feedback**, in which an effect strengthens its own cause, drives the explosive rising phase of the spike.",
  "The rise continues while inward sodium current exceeds the **outward potassium and leak currents**."]),
("**Threshold** is the voltage at which inward and outward currents balance. Just below threshold, outward current wins and the membrane returns to rest; just above it, inward current wins and the rise runs to completion.",
 ["A tiny difference in starting voltage therefore produces an **all-or-none** difference in outcome, as with the 6 and 7 mV stimuli."]),
("Two slower processes end the spike. **Sodium inactivation** removes the inward drive, and delayed **potassium activation** increases the outward current.",
 ["Sodium activation is fast enough to complete the rise before these slower processes catch up.",
  "Drugs that block sodium channels, such as the **local anesthetic lidocaine**, keep nerves from reaching threshold and so silence pain signals."]),
]

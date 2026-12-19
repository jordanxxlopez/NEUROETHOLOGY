# Lecture 0 Version 4, slides 47-59 and Key takeaways.
S = {}

S[47] = [
("An object moving across a **locust's** field of view and then turning toward it changes the visual pattern from **sideways motion** to **expansion**. Some neurons respond strongly to this change with a short **burst** of impulses before the animal moves.",
 ["The burst is timed precisely enough to compare with the object's **path**."]),
("An **electrode** is a conductor that detects electrical changes in nearby tissue. **Santa Rita and colleagues** placed a fine **wire hook** around a locust's nerve cord, and an **amplifier** made the small voltage changes measurable.",
 ["Each brief impulse appears as a **spike** in the recording.",
  "Closely spaced spikes mark a high **rate** of activity."]),
("The researchers presented objects moving along **several paths**: some crossed the visual field, and others began to **approach** partway through a trial. The timing and strength of the bursts differed across paths.",
 ["A neural recording resolves responses to events that last only an **instant**.",
  "Extracellular hook electrodes allow recording in an **intact, behaving** insect."]),
]

S[48] = [
("A single electrical recording resolves **individual impulses**, while **calcium imaging** follows activity across a large population of cells. Active neurons take in **calcium ions**, and a **calcium indicator** is a molecule that changes its brightness as calcium levels change.",
 ["A microscope records the **light** the indicator emits.",
  "Indicators such as **GCaMP** are proteins that the animal's own cells can be engineered to make."]),
("A **larval zebrafish** is small and **transparent**, so researchers can focus through much of its brain while it is alive. **Cong and colleagues** built a system that tracks the fish as it swims and images its brain at the same time.",
 ["Cameras record the same fish from **different angles**.",
  "The resulting views connect changes in the brain with movement through water."]),
("Calcium imaging gives each activity signal a **location** in the brain. Some groups of cells change together as **prey approaches**, while others change as the fish **turns**.",
 ["The light signal rises and fades **more slowly** than an individual impulse.",
  "It is especially useful for comparing activity across **many regions** during the same event."]),
]

S[49] = [
("A prey animal passing in front of a larval fish can make it **turn its eyes inward** and **flick its tail** in quick succession. A recording of brain activity through the trial contains responses to each of these events.",
 ["The **order** of the events helps distinguish possible roles for the active cells."]),
("**Oldfield and colleagues** used **three cameras** during a hunting task: one recorded changes in light from the brain, a second followed the eyes, and a third tracked the prey and the tail. A **shared clock** assigned a common time to all three views.",
 ["Synchronized recordings place brain activity and behavior on **one timeline**.",
  "Even a small timing error could reverse the apparent order of events."]),
("A researcher can align several trials to the **first inward eye movement**. Activity tied to prey position begins at different times across trials, while activity linked to the **start of pursuit** lines up closely.",
 ["Trials without a turn provide another **comparison**.",
  "Cells whose activity precedes the movement are candidates for **starting** the hunt."]),
]

S[50] = [
("A dog can turn its head while its feet stay still, so a single point at the center of its body misses most of its movement. Researchers instead follow several recognizable **body locations**, whose arrangement describes the animal's **pose**.",
 ["A sequence of poses captures the **movement**."]),
("In **pose estimation**, a computer learns to locate body parts in video. A person first labels examples such as the **nose** and **paws**, and the software uses them to find the same points in other frames.",
 ["Positions can then be compared **over time**.",
  "A change in the angle of the head becomes **measurable**."]),
("A paw can disappear behind another leg, and a tracker may **jump** to the wrong position when it reappears. **Tang and colleagues** checked predictions against frames that a person labeled independently.",
 ["A sudden jump can resemble a genuinely **fast movement**.",
  "Measuring tracking **errors** is what makes pose data reliable."]),
]

S[51] = [
("A **desert ant** covers ground far beyond the view of a close camera, while from a distance the ant becomes hard to tell from a pebble. Following the ant with a **moving camera** preserves detail but makes the whole landscape move across the recording.",
 ["Desert ants forage alone on hot ground, often **far** from the nest."]),
("**Haalck and colleagues** used features of the ground to **align overlapping frames**. A stone visible in successive images provides a fixed reference, and several such features let the software estimate how the camera moved.",
 ["The ant's position is then placed on a **common map**.",
  "Its route extends beyond the edges of any single frame."]),
("**Computational neuroethology** uses quantitative methods to describe behavior in relation to an animal's surroundings and nervous system. A mapped route reveals where an ant **searched**, which stretches it **retraced** and where it turned near a landmark.",
 ["The study reconstructed foraging paths from **93 videos**.",
  "Such events supply natural conditions for studying **navigation**."]),
]

S[52] = [
("Two **bumblebees** approaching a feeder may cross in front of a camera, briefly occupying the same part of the image. As they separate, the camera again records two bodies, and their **identities** can be swapped.",
 ["A count of insects stays accurate even if their labels switch.",
  "The **flight history** of each bee would then be wrong."]),
("Tracking software links detections across successive frames, using **position and direction** to judge which movement is plausible. A **second camera** records the same encounter from a different angle.",
 ["A pair that overlaps in one view can stay **separate** in the other.",
  "Matching the two views helps resolve the crossing."]),
("**Triangulation** uses different views of the same point to estimate its location in **three-dimensional** space. **Stiemer and colleagues** used paired cameras to reconstruct the flight paths of individual bees.",
 ["A bee could pass **above** a neighbor even when their paths appeared to cross.",
  "Keeping identities lets researchers follow each bee **through** an encounter."]),
]

S[53] = [
("A **fruit fly** covered in dust has several body regions to clean. Its **front legs** sweep across its head and rub together to clear themselves, while its **hind legs** clean the abdomen and wings.",
 ["Some of these movements compete for the **same time** and **limbs**."]),
("**Zhang, Mueller and colleagues** recorded flies after applying dust and assigned each stretch of video to a particular **action**. **Head cleaning** tended to come first, and cleaning of the **rear body** became more common later.",
 ["Individual flies varied in the order and duration of shorter bouts.",
  "A **behavioral sequence** records which action follows which."]),
("One explanation for the changing sequence is that cleaning **reduces sensory input** from a dusty region, so signals from other regions gain more influence. The dirtiest region at any moment wins the competition for the legs.",
 ["Varying the sensory input tests which action the fly selects **next**.",
  "This **suppression hierarchy** turns competition among movements into an orderly sequence."]),
]

S[54] = [
("A **fruit fly** walking across a surface receives **touch signals** from its legs, where many small **bristles** respond when something bends them. Neurons at the bristles carry this information inward.",
 ["Natural contact often stimulates several parts of the body **at once**.",
  "Isolating one source of input makes its effect easier to measure."]),
("**Optogenetics** uses light-sensitive proteins to change the activity of selected cells. **DeAngelis and colleagues** made the **bristle neurons** of flies sensitive to light and flashed a random pattern of small spots across the floor with a projector.",
 ["A camera recorded each walking fly.",
  "The team matched the position of each flash to the part of the fly it reached."]),
("Activating bristle neurons on **one side** often made the fly **turn away** from that side. Stimulating different legs changed the **direction** or **speed** of walking.",
 ["The response depended on exactly **where** the light fell.",
  "The experiment linked a particular sensory input to **steering** while the fly stayed free to choose its path."]),
]

S[55] = [
("A spot of light can itself be a **sensory event** for a fly, so a turn after a pulse could reflect the visible flash rather than the activated touch neurons. Both events occur together in the experimental fly.",
 ["A **comparison group** separates their effects."]),
("DeAngelis and colleagues exposed **control flies** to the same pattern of light. In these flies, the light could not activate the targeted cells in the same way.",
 ["The camera followed spontaneous walking in both groups.",
  "The comparison concerned turns **consistently linked** to the pulse."]),
("The control flies lacked the **reliable steering response**. In the experimental flies, the side of activation **predicted** the direction of turning, which shows a causal effect of the targeted sensory neurons.",
 ["Activating these neurons can **bias an ongoing walk**.",
  "Ordinary turns also draw on **other sensory pathways**."]),
]

S[56] = [
("**Floating plants** form thick mats along the edges of lakes, hiding the fish beneath them from cameras above. **Weakly electric fish** keep emitting pulses there, and each pulse spreads through the surrounding water.",
 ["A set of underwater **electrodes** can detect each pulse from several positions."]),
("**Migliaro and colleagues** placed groups of electrodes beneath **water hyacinths** in **Uruguay**. A passing fish produced stronger signals at some electrodes than at others, and the pattern changed as it moved.",
 ["Software estimated each fish's **position** from these differences.",
  "The timing and shape of the pulses helped distinguish **individuals**."]),
("Recordings continued through **daylight and darkness**. More fish occupied the **interior** of the plant mats than the edges, and fish entered and left recording areas more often at **night**.",
 ["**Field neuroethology** studies sensory and motor activity under the conditions in which animals live.",
  "The fish's own electrical output made its behavior measurable **under cover**."]),
]

S[57] = [
("Bats can share a roost while spending very different amounts of time near one another. Inside a crowded roost, identifying which animals are **close together** is difficult for an observer.",
 ["An observer at the entrance can record only when each animal **leaves**."]),
("**Biologging** uses instruments carried by animals to record aspects of their behavior or environment. **Ripperger and colleagues** fitted wild **vampire bats** with small **wireless tags** that register other tags nearby.",
 ["Each tag transmits an **identifying signal**.",
  "Nearby tags receive and store each encounter, and a receiving station collects the records."]),
("Repeated encounters define a pattern of **association** within the group. Some pairs remain close for long periods, while others meet briefly or rarely.",
 ["Vampire bats **share blood meals** by regurgitation with roost mates that have failed to feed.",
  "Proximity records reveal the **social network** within which such sharing takes place."]),
]

S[58] = [
("Several **crows** may call at once near a nest, so a distant microphone captures the group but cannot easily tell which bird called. A small **recorder** attached to one bird travels with it and picks up its own calls and those of nearby birds.",
 ["Calls too quiet for a distant observer enter the recording."]),
("**Baglione and colleagues** fitted free-ranging **carrion crows** in northern **Spain** with lightweight recorders that measured **sound** and **body movement** together. A recording could contain a parent's call followed by the **begging** of a chick.",
 ["Some nests also held a young **great spotted cuckoo**, a brood parasite.",
  "Its calls formed a distinct part of the sound environment."]),
("A computer learned to sort calls into **categories** from labeled recordings. **Loudness** alone was unreliable, because a close neighbor can call loudly, so the researchers checked classifications against calls of **known origin**.",
 ["Carrion crows in northern Spain often breed **cooperatively**, with extra adults helping at the nest.",
  "The resulting record follows one bird through **changing social settings**."]),
]

S[59] = [
("A flock of seabirds feeding near the surface can mark a **school of fish**, though much of the hunt may already have happened underwater. **African penguins** approach fish from below and drive the school **upward**.",
 ["Other birds then gain access to prey near the **surface**."]),
("**McInnes and Pistorius** equipped penguins with **cameras**, and some also with **depth recorders**. Matching the two records placed each encounter with prey at a particular **depth**.",
 ["The camera recorded prey and other predators along the way.",
  "The first contact with a school could occur far below the visible flock."]),
("In several hunts the penguins found fish more than **33 meters** below the surface. Other seabirds joined the pursuit **17 to 154 seconds** later, once the school reached shallower water.",
 ["Underwater herding by penguins decides which **predators** can reach the food.",
  "Animal-borne cameras reveal events no **surface observer** could see."]),
]

TAKEAWAYS = [
    ("Neuroethology connects nervous systems to natural behavior.", "A seal following a wake must detect water movement with its whiskers and use that information to steer."),
    ("Related fields explain different parts of behavior.", "Ethology describes actions, neuroscience studies neural processes, and behavioral ecology links actions to survival and reproduction."),
    ("Animals live in different sensory worlds.", "A bee sees ultraviolet patterns on petals, and an electric fish detects nearby objects in darkness through its own electric field."),
    ("Behavior has a scientific history.", "Darwin linked behavior to evolution, Pavlov measured learning, and von Frisch, Lorenz and Tinbergen built the experimental study of natural behavior."),
    ("The question guides the choice of animal.", "Squid giant axons revealed the nerve impulse to Hodgkin and Huxley, and electric fish let Bullock study sensing in behaving animals."),
    ("Methods connect neurons to actions.", "Electrodes and calcium imaging record neural timing, tracking measures movement, and optogenetics tests which neurons cause a behavior."),
]

# Lecture 2 Version 3, full length: the V3 content-first text with each paragraph expanded
# to the 5-7 line rule (about 75-85 words) using added teaching content, not filler.
import copy
import content_l2_v3 as base

TITLES = base.TITLES
TAKEAWAYS = base.TAKEAWAYS

ADD = {
(2,1): "The nest is a small tunnel of plant material that the male glues together with a sticky secretion from his kidneys. After spawning, he guards the eggs inside it and fans water through the nest to supply them with oxygen.",
(2,2): "The red comes from carotenoid pigments that the fish obtains from its diet, so a bright belly also advertises a well-fed, healthy male. The color fades once the breeding season ends.",
(2,3): "Near the center of his territory a male attacks almost any intruder, while near the edge his aggression weakens. Each territory therefore has a zone of strong defense around the nest.",

(3,1): "The red models ranged from roughly fish-shaped forms to an oval or a flattened lump, all sharing a red lower surface and a single painted eye. The realistic model was a carefully made stickleback replica in neutral colors.",
(3,2): "The same sensitivity appeared outside the experiments: Tinbergen's aquarium males turned to threaten red mail vans passing by the laboratory window. A patch of red was enough to set off the attack posture.",
(3,3): "Responses of this kind recur throughout animal behavior. Herring gull chicks, for example, peck at a red spot on the parent's bill to beg for food, and a simple stick with a red spot draws the same pecking.",

(4,1): "Even a thin wafer with a red underside and one eye spot released attack. The response followed what the dummy carried on its lower body rather than how closely it resembled a fish.",
(4,2): "Females, in turn, respond to the male's red belly and zigzag dance, while the male responds to the female's swollen belly and head-up posture. Each partner reads a different set of features in the other.",
(4,3): "Ignoring details such as fin shape or exact body length keeps the response consistent across many different intruders. Each intrusion meets the same rapid sequence of approach, threat and attack.",

(5,1): "Contests between neighbors therefore tend to settle at the boundary, where each male's tendencies to attack and to flee are roughly balanced. A male chased back into his own territory turns and attacks his pursuer.",
(5,2): "The owner's attack and the neighbor's avoidance are both released by red. What differs is the internal tendency each fish brings to the encounter, a strong drive to attack near his own nest and a strong drive to flee on foreign ground.",
(5,3): "Tinbergen described this as a balance between attack and escape that shifts with distance from the nest. The same sign stimulus feeds both tendencies, and location decides which one wins.",

(6,1): "Space near good nest sites is scarce in a crowded breeding area, so a vacated territory is quickly claimed. Neighbors are drawn into the gap as soon as the owner's display stops.",
(6,2): "A red belly is visible from a distance, so it can keep neighbors away without the owner approaching them. Neighbors that see red in a territory treat it as defended ground.",
(6,3): "The red belly works at close range during fights and at longer range in holding boundaries. The same color pattern serves both roles throughout the breeding season.",

(7,1): "The posture aims the male's raised spines and broad, colored side at the opponent. Stickleback spines lock upright and make the fish hard for predators to swallow, so a raised spine also displays the fish's armament.",
(7,2): "Tinbergen noted that the head-down posture closely matches the movement a male uses to dig his nest pit. He interpreted the threat display as digging performed out of context, a sign of conflict between attacking the rival and staying with the nest.",
(7,3): "A rival that combines red, head-down posture and raised spines draws the strongest response from an owner. The same combination produces the strongest retreat in a neighbor.",

(8,1): "The difference came from the movement the owner could make. Posture works as a sign stimulus in a live fish as well as in a dummy.",
(8,2): "Threat signals often reveal readiness to attack because they use the same orientation and muscles that begin an attack. The head-down tilt points the snout and spines at the rival, the first stage of a charge.",
(8,3): "Escalated fights cost energy, risk injury and pull the owner away from his nest and eggs. Settling disputes by display protects both the eggs and the owner's condition through a long breeding season.",

(9,1): "Tinbergen took the summation rule from earlier work on fish behavior and stressed that it involves different stimuli acting at once. The male's response grows with the number of relevant features a rival presents.",
(9,2): "In red light, where the belly loses its color contrast, a female still responds fully to a strongly dancing male, because the dance by itself supplies enough input to the sum.",
(9,3): "Internal state and sign stimuli can make up for each other: a strong internal state compensates for weak stimuli, and strong stimuli compensate for a weak state. This trade-off is called double quantification.",

(10,1): "The female's head-up posture also displays her swollen, silvery belly to the male. Leading follows the male's zigzag dance, as he swims toward the nest with the female behind him and points his snout into the entrance.",
(10,2): "The male's response follows the posture he sees, so a change in the dummy's angle changes his behavior on the spot. Rivals and mates are sorted by one geometric feature of the body.",
(10,3): "After spawning, the male drives the female away and takes over care of the eggs alone. He fans water through the nest to supply oxygen and guards the brood until the young disperse.",

(11,1): "In the breeding season, gravid females are the fish that carry this shape, so a swollen belly reliably marks a partner ready to spawn. The silvery sheen of a gravid female adds to the effect.",
(11,2): "Males in breeding condition court almost any swollen, fish-shaped object placed near the nest. The shape drives courtship so strongly that it overrides the identity of the fish carrying it.",
(11,3): "A ready female presents two courtship features at once, a swollen abdomen and the head-up posture. The two add to make her the strongest courtship stimulus a male can meet.",

(12,1): "Each step in courtship releases the partner's next step, so male and female move through the sequence in alternation. The female's head-up posture releases leading, and the male's leading releases her following.",
(12,2): "After laying her eggs, the female slips out through the far side of the nest, and the male swims in after her to fertilize them. Each stage of spawning has its own trigger and its own sense.",
(12,3): "A releasing mechanism matched to its task allows each action to wait for the stimulus that signals the right moment. The sequence advances only when each partner supplies the next cue.",

(13,1): "His first attack on a red dummy and his first courtship of a swollen one were complete and correctly aimed. No earlier contact with rivals or mates was needed for either action.",
(13,2): "Rising hormone levels in spring bring the male into the state where these responses appear. The same hormones drive nest building, red coloration and territorial behavior.",
(13,3): "Built-in responses suit an animal that typically breeds within its first year and has little chance to learn from older fish. A young male can hold a territory and court successfully in his first season.",

(14,1): "The whole sequence runs smoothly from start to finish and repeats each time an egg leaves the nest. Its form is so consistent that it can be recognized in any individual goose.",
(14,2): "Geese nest on the ground, where eggs are easily nudged out of the nest by the sitting bird's own movements. Retrieval is therefore a frequent task during the weeks of incubation.",
(14,3): "Lorenz and Tinbergen treated this pairing as a general feature of instinctive behavior. A fixed core supplies the basic movement, and steering adapts it to each situation.",

(15,1): "These small, incomplete movements are **intention movements**, early fragments of the full act. They show the behavior building toward release before it appears in complete form.",
(15,2): "Appetitive behavior is flexible and changes with the situation, while the act it leads to is stereotyped. Looking, stretching and shifting on the nest vary from trial to trial.",
(15,3): "Ethologists call the stereotyped final act the **consummatory act**, in contrast to the variable appetitive behavior that comes before it. The egg roll is the consummatory act of retrieval.",

(16,1): "A smooth, rounded outline is the visual sign stimulus that starts retrieval. Almost anything with that outline near the nest draws the goose's neck toward it.",
(16,2): "A soft or yielding surface marks the object as something other than an egg, and the goose withdraws. The peeled duck egg's soft, edible surface released feeding instead of rolling.",
(16,3): "Broad visual criteria and strict tactile ones allow the goose to respond quickly to anything egg-shaped while sparing effort on objects that are not eggs.",

(17,1): "Even a slight protrusion, such as a paper fringe, was enough to start nibbling. The goose worked her bill along the edge instead of continuing the roll.",
(17,2): "In ground-nesting birds, removing broken shell keeps the nest clean and less conspicuous to predators. Tinbergen later showed in gulls that eggshells left near a nest attract egg-hunting predators.",
(17,3): "The bill's contact with an object supplies a steady stream of information that can redirect behavior at any point in the movement.",

(18,1): "Each action changes the goose's position or contact, which brings the stimulus for the following action into reach. The chain advances one link at a time.",
(18,2): "A peeled egg passes the visual link and releases eating at the tactile link, while a fringed cardboard egg releases nibbling at the same point.",
(18,3): "Tinbergen described many behaviors as such chains, including stickleback courtship, where each partner's action releases the following action of the other.",

(19,1): "Accepting a wide range of objects early in incubation means that a real egg rolling out of the nest is almost never missed. Errors toward acceptance cost the goose little.",
(19,2): "The roll is calibrated to the dimensions of a goose egg, so objects far from that size defeat the movement even when they are accepted.",
(19,3): "Goose eggs are large, pale and smooth, so shape and surface identify them reliably while color adds little information.",

(20,1): "Movement along the midline brings the egg straight back toward the body. Movement across it keeps the egg from rolling away to either side.",
(20,2): "The corrections follow each wobble closely, keeping the egg centered under the bill as it travels up and over the rim.",
(20,3): "Lorenz and Tinbergen built the title of their 1938 paper around this pairing: taxis and instinctive action in the egg-retrieving behavior of the graylag goose.",

(21,1): "The neck travels all the way back to its end position, just as it would with an egg in place.",
(21,2): "The two parts of retrieval depend on different inputs: the corrections need the egg, and the roll does not.",
(21,3): "Once released, an open-loop movement follows a stored motor pattern in the brain that sets the timing and sequence of muscle activity from start to finish.",

(22,1): "The bill moved toward the side where the cylinder was heading and pulled it back toward the midline.",
(22,2): "Each correction is triggered by the object pressing against one side of the bill, so the steering responds to touch in real time.",
(22,3): "Feedback control of this kind handles the irregular movements that no stored program could predict in advance.",

(23,1): "Its flat faces kept it from wobbling as it slid across the ground.",
(23,2): "The form of the roll stayed the same when steering was absent, matching its form during normal egg retrieval.",
(23,3): "Feedback steering is added when the situation calls for it, while the stored roll runs the same way every time.",

(24,1): "The roll and the corrections use the same neck muscles but are driven by different signals in the nervous system.",
(24,2): "Closed-loop control is accurate in an unpredictable world but slower, because each correction waits for new sensory information.",
(24,3): "Open-loop control is fast and smooth, and it runs to completion once it has started.",

(25,1): "The roll's fixed curve brought the bill to the wrong point on the larger object, and the object slid away under pressure.",
(25,2): "With no completed retrieval, the settling movement that normally ends the sequence was never released.",
(25,3): "Low motor flexibility is typical of fixed action patterns, which are tuned to the objects an animal normally meets.",

(26,1): "The roll continued at its normal speed and along its normal path, as if nothing had changed under the bill.".replace(", as if nothing had changed under the bill", ""),
(26,2): "Settling is released by the completed roll itself, independent of where the egg ends up.",
(26,3): "Information about the egg's arrival plays no part in ending the sequence; the stored program ends the behavior on its own schedule.",

(27,1): "The goose kept the same effort when the object resisted, rather than pushing harder.",
(27,2): "Muscle tone helps the neck hold the egg steady against the breast during the roll.",
(27,3): "A stored force level matched to real eggs gives a smooth, gentle roll that is unlikely to crack the egg being moved.",

(28,1): "The lift is timed within the roll, so it occurs at the same point in the movement whatever the egg's starting position.",
(28,2): "The goose kept her usual timing instead of shifting her body forward to match the nearer egg.",
(28,3): "A fixed timing works because eggs that roll out of a natural nest stop at a similar distance from its rim.",

(29,1): "Speed matters when an egg is rolling away from the nest and could be lost or chilled.",
(29,2): "These misfires appear when the object or the nest is changed; under natural conditions they rarely arise.",
(29,3): "Many animal movements, from walking to swallowing, combine a central program with sensory steering in the same way.",

(30,1): "The decline came quickly, within a single series of repeated presentations.",
(30,2): "The waning was specific to rolling, while other behaviors directed at the egg and the nest continued.",
(30,3): "Lorenz modeled this as action-specific energy: readiness for each fixed action pattern builds up over time and is used up each time the pattern runs.",

(31,1): "The substituted movement is one the goose performs often while sitting on the nest.",
(31,2): "Classic examples include sticklebacks digging during a boundary fight and birds preening in the middle of a conflict.",
(31,3): "Displacement actions arise when competing tendencies block each other and a third, readily available action appears instead.",

(32,1): "Each process weakens a response in a different way and leaves a different set of behaviors intact.",
(32,2): "Habituation also fits poorly, because the egg itself still drew the goose's attention and her neck extension.",
(32,3): "This internal contribution builds up again with time, so the roll returns after a period of rest.",

(33,1): "The change appeared after a pause in testing, during which the goose had been incubating her own eggs.",
(33,2): "Days of sitting on her own clutch gave her repeated close contact with real goose eggs.",
(33,3): "Many birds come to recognize their own eggs through experience, which helps them reject eggs laid by other birds.",

(34,1): "Biting exposed shell edges fits the removal of broken eggs, which is useful through most of incubation.",
(34,2): "The goose could still see and touch the open shell, yet the action it released had changed completely.",
(34,3): "In many birds, chicks call from inside the egg before hatching, and these calls help coordinate the parent's behavior with hatching.",

(35,1): "The two questions are separate: whether a response needs experience to appear, and whether experience can change it afterward.",
(35,2): "Fixed motor patterns and flexible recognition of their targets develop on separate tracks.",
(35,3): "Both processes sharpen the goose's focus on her own eggs as hatching approaches.",

(36,1): "The method raises aggression-related genes in the brains of adult males taken from the wild, where territorial behavior is natural and well described.",
(36,2): "In teleost fish the forebrain develops by folding outward, so its regions sit in different positions from those of mammals while carrying out related functions.",
(36,3): "Neuropeptides such as vasotocin and transmitters such as serotonin are among the most important of these signals.",

(37,1): "Stress hormones such as cortisol rise during fights and help mobilize energy for the encounter.",
(37,2): "In many fish, vasotocin influences aggression, courtship and the response to rivals.",
(37,3): "The network includes regions that detect social signals, control hormones and store social memories.",

(38,1): "The thin, partly transparent skull of the stickleback makes the brain easy to reach.",
(38,2): "Spreading expression through more tissue increases the number of neurons that carry the new gene.",
(38,3): "Aggression-related peptides such as vasotocin are made and act in this part of the brain.",

(39,1): "Green and other colored fluorescent proteins are standard tools for marking cells in living tissue.",
(39,2): "Herpes simplex virus naturally infects neurons, which makes it well suited to delivering genes to the brain.",
(39,3): "The glowing cells reveal the region and the cell types in which the delivered gene is working.",

(40,1): "Promoters work by recruiting the transcription machinery to the start of the gene they control.",
(40,2): "Strong expression lasting several weeks gives a long window in which the gene can act on behavior.",
(40,3): "The time course of a gene's effect on behavior follows the time course of its protein in the cells.",

(41,1): "Removing the virus's own genes keeps it from causing disease while preserving its ability to enter neurons.",
(41,2): "Adult delivery also places the gene in fish whose territorial behavior developed naturally in the wild.",
(41,3): "Present signaling is what changes over a territorial season, as hormones and peptides rise and fall.",

(42,1): "In mammals, vasopressin also regulates water balance through the kidney, while within the brain it shapes social behavior.",
(42,2): "Ectopic expression puts the peptide in contact with neurons that normally receive little of it.",
(42,3): "Different receptor types can produce opposite effects in different brain regions, so the location of release shapes the behavioral result.",

(43,1): "Breathing rate is a sensitive sign of a fish's physiological arousal.",
(43,2): "Such a long effect from one dose means the peptide sets off processes that outlast its own presence.",
(43,3): "Faster breathing supplies more oxygen for the high energy demands of a fight.",

(44,1): "Charges are easy to count and reflect how strongly a male is driven to expel the intruder.",
(44,2): "Doubling the charge rate turns a moderately aggressive male into a highly aggressive one.",
(44,3): "Biting depends on contact and on whether the intruder flees or fights back.",

(45,1): "One peptide can therefore raise or lower aggression depending on its time course.",
(45,2): "Receptors exposed to a constant high level of peptide often become less sensitive, a process called desensitization.",
(45,3): "Short and long exposures to the same hormone or drug can have different effects in many animals, including humans.",

(46,1): "Breaking down transmitter keeps signals brief, so each release carries a distinct message.",
(46,2): "Drugs that block MAO raise monoamine levels and are used in medicine to treat depression.",
(46,3): "In mammals, MAOA mainly breaks down serotonin and norepinephrine, while MAOB mainly breaks down other monoamines.",

(47,1): "A single added enzyme raised the average charge rate by more than half.",
(47,2): "Slower breathing matches lower levels of transmitters that normally speed breathing.",
(47,3): "Separate signaling systems allow behavior and physiology to be adjusted independently.",

(48,1): "In many species, including mammals, drugs that raise serotonin reduce aggression.",
(48,2): "Monoamines act on brainstem regions that set the rhythm of breathing.",
(48,3): "Monoamine systems arise from small clusters of neurons in the brainstem that send fibers throughout the brain.",

(49,1): "Stable individual differences in aggression are common across animals.",
(49,2): "A male's response to the same intruder rose after the gene took effect.",
(49,3): "Temperament itself reflects a mix of genes, development and experience.",

(50,1): "Fast recovery leaves the fish's normal behavior intact well before any behavioral testing.",
(50,2): "Fish given saline swam and defended their territories normally.",
(50,3): "Biological processes run on many timescales, from milliseconds for a nerve impulse to days for changes in gene expression.",

(51,1): "Each nesting male was kept at 18°C in his own tank, visually isolated from neighbors before the encounter.",
(51,2): "Each region gives its own snapshot of which genes are being read at that moment.",
(51,3): "Hours of changing gene expression follow minutes of territorial challenge.",

(52,1): "Many responding genes fell rather than rose in the first hour.",
(52,2): "Different gene sets at each time point reflect a sequence of distinct cellular processes.",
(52,3): "Early waves often involve fast-acting regulatory genes, and later waves involve genes for longer-lasting changes in the cell.",

(53,1): "Genes switched on this way, called immediate early genes, are classic markers of recent neural activity.",
(53,2): "Each wave sets up the next, so the response continues long after the first trigger.",
(53,3): "Territorial males improve at detecting and repelling intruders with experience and patrol the places where earlier intrusions occurred.",

(54,1): "The split appeared after the regions had changed in step through the first hour.",
(54,2): "The telencephalon's hippocampus homolog supports learning where intrusions happened.",
(54,3): "The same gene can be turned up in one region and down in another after the same encounter.",

(55,1): "Transcription factors are themselves controlled by signals such as calcium and hormones, which links neural activity to gene expression.",
(55,2): "In other animals, irf8 and cebpb are known as regulators of immune genes.",
(55,3): "Immune-related genes in the brain also respond to stress and social challenge.",

(56,1): "Each candidate gene is a possible link between a social encounter and later behavior.",
(56,2): "These results turn two candidate pathways into confirmed influences on territorial aggression.",
(56,3): "Genes identified by both approaches are the strongest candidates for controlling aggression.",

(57,1): "These marks can be added or removed within minutes to hours in response to neural activity.",
(57,2): "A gene with more of this mark nearby is more likely to be read.",
(57,3): "Lasting chromatin changes are one way experience leaves a trace in the brain that shapes future behavior.",

(58,1): "Enzymes called histone acetyltransferases add these marks, and histone deacetylases remove them.",
(58,2): "Enhancers can lie far from the genes they control and loop around to contact them.",
(58,3): "Priming could explain why males respond faster or more strongly to repeated intrusions.",

(59,1): "The fixed form of a behavior comes from stored motor programs, while its timing and strength come from the brain's state.",
(59,2): "Hormones, peptides and gene expression all contribute to this lasting change.",
(59,3): "A male's attack on the first intruder of the day can differ in strength from his attack an hour later, after gene expression has shifted.",
}

S = copy.deepcopy(base.S)
for (n, g), extra in ADD.items():
    lead, sup = S[n][g - 1]
    S[n][g - 1] = (lead, sup + " " + extra)

ADD2 = {
(18,3): "The goose never needs one detailed picture of an egg, because each link checks a single property.",
(20,1): "The roll and the steering are two motions at right angles to each other.",
(21,1): "The roll keeps its normal speed and ends at the breast.",
(21,2): "The steering is the part of retrieval that tracks the egg itself.",
(22,3): "Each wobble differs, so the steering is computed afresh on every retrieval.",
(23,1): "Pushing the cube home took a single smooth inward movement, because the cube held its line across the ground.",
(23,2): "Steering movements scale with the object's sideways motion, from none for a cube to large swings for an egg on the rim.",
(23,3): "This division keeps the core movement reliable while the steering absorbs whatever the ground and the egg do.",
(24,3): "Fast, stereotyped movements in many animals, such as a frog's tongue strike at prey, run in this open-loop way.",
(25,2): "The goose stayed upright over the jammed object instead of advancing to the following stage of incubation behavior.",
(26,1): "The film frames record the head moving smoothly through the space where the egg had been and ending at the breast in its usual final position.",
(26,2): "The goose ends the sequence the same way whether the retrieval succeeded or failed, and her incubation resumes with the clutch she has.",
(27,1): "Heavier objects simply stopped moving partway through the roll.",
(27,3): "Because real eggs vary little in weight, one preset force serves nearly every retrieval.",
(29,1): "A preset roll also spares the nervous system from computing each part of the movement anew.",
(29,3): "Walking in many animals relies on rhythm-generating circuits in the spinal cord, with feedback from the legs adjusting each step.",
(30,1): "The goose stayed alert and active at the nest, attending to each egg even as her rolling stopped.",
(31,1): "Her neck extension, the first link of retrieval, still appeared in its normal form.",
(31,3): "The particular action that appears depends on what the situation and the animal's state make available.",
(32,1): "Each acts at a different level: the receptors, the muscles or learning in the brain.",
(32,2): "The decline lay inside the nervous system, in the readiness for one movement.",
(32,3): "Repeated use pushes one action below threshold while leaving others above it.",
(33,2): "Experience with her own eggs gave her a sharper standard for what counts as an egg.",
(34,1): "Such biting would injure hatching chicks if it continued at hatching time.",
(34,2): "Hatching chicks were now treated as part of the clutch to be protected.",
(35,1): "Innate responses provide a working starting point, and experience refines them.",
(35,2): "The goose rolls a real egg in exactly the same way at the start and at the end of incubation.",
(35,3): "Experience and internal state act through the same releasing mechanisms that sign stimuli use.",
(37,2): "Vasotocin neurons also send fibers to other brain regions, where the peptide acts as a neuromodulator, and differences in vasotocin signaling accompany differences in aggression between individual fish.",
(38,3): "Delivery to the anterior diencephalon places the gene near the neurons that normally produce vasotocin.",
(40,1): "Strong promoters drive high levels of protein, and weak ones drive low levels.",
(40,2): "The slow rise reflects the time needed for protein to build up inside the infected neurons.",
(40,3): "Peptide made from the delivered gene accumulates gradually before reaching effective levels.",
(41,3): "The delivered gene acts on circuits that are already fully formed and working.",
(42,2): "Peptide reaching new sites can act on receptors that are normally beyond its reach.",
(43,1): "Each opercular beat pumps water over the gills, where oxygen is taken up into the blood.",
(43,2): "The peptide itself breaks down in under a minute, so its lasting effect runs through downstream signaling.",
(43,3): "Vasotocin thus links the brain's social signals to the body's physical preparation for action.",
(44,2): "A rise of this size changes the course of an encounter with an intruder.",
(44,3): "The intruder in the flask can neither flee nor fight back, so charging reflects the resident's own drive.",
(45,1): "The direction of the effect depends on whether the signal is brief or sustained.",
(45,2): "Changes in receptor number or sensitivity can reverse how a peptide affects behavior.",
(45,3): "Timing is as important as amount in chemical signaling.",
(46,1): "MAO sits on the outer membrane of mitochondria inside nerve terminals and other cells, where its activity sets the background level of monoamines in the brain.",
(46,2): "Blocking MAO prolongs monoamine signals, while adding MAO shortens them, so small changes in this enzyme shift the overall tone of monoamine signaling.",
(46,3): "Delivering MAOA to a fish adds extra capacity to an enzyme system the fish already has.",
(47,1): "Individual males differed widely in how much their charging rose, and lowering monoamine signaling released aggression that serotonin normally restrains.",
(47,2): "The drop was small but consistent across the treated males, and breathing slowed even as the males became more aggressive.",
(47,3): "The AVP pathway acts on aggression with little effect on resting breathing, while the monoamine pathway acts on both at once.",
(48,1): "Serotonin acts through receptors in brain regions that control social behavior and impulsive action. Low serotonin accompanies more impulsive, aggressive responses in fish, rodents and primates.",
(48,2): "Serotonin and norepinephrine both raise the rate of breathing movements, so lowering them with extra enzyme slows the breathing rhythm.",
(48,3): "From these clusters, monoamines reach the forebrain, the brainstem and the spinal cord.",
(49,1): "In sticklebacks, some males are consistently bolder and more aggressive than others.",
(49,2): "The effect of each gene added to the male's own natural level of aggression.",
(49,3): "Brain chemistry can shift a male's aggression within weeks, while his baseline temperament stays with him.",
(50,1): "Breathing offers a simple way to follow recovery through the first hours.",
(50,2): "Aggression measured at two weeks reflects the delivered gene.",
(50,3): "Hormones act over minutes to hours, and changes in gene expression over hours to days.",
(51,1): "The intruder was a smaller male, which a resident readily treats as a rival to expel.",
(51,2): "Thousands of genes are read at once, giving a full picture of each region's response.",
(51,3): "A single encounter keeps shaping a male's brain long after it ends.",
(52,1): "Reduced expression early on may reflect genes being shut down as the brain shifts into a challenge state.",
(52,2): "The 60-minute peak marks the point of largest overall change in the brain.",
(52,3): "This progression moves the brain from an immediate reaction toward recovery and preparation.",
(53,1): "Calcium enters through channels that open when the neuron fires.",
(53,2): "This cascade allows a single short event to drive a long program of change in the neuron.",
(54,1): "From 120 minutes onward, the two regions followed partly different molecular paths.",
(54,2): "The diencephalon's hypothalamus links the same encounter to hormones and stress, so each region turns the encounter into its own kind of response.",
(56,2): "Raising either gene made males charge more often at an intruder.",
(56,3): "Regulators that control whole groups of genes, such as irf8 and cebpb, can shift many processes at once.",
(57,1): "Open, acetylated regions sit near genes that are actively in use.",
(57,2): "A mark and a transcript rising together are typical of a gene being switched on.",
(57,3): "Chromatin marks can last longer than the RNA they help produce.",
(58,3): "Lasting changes in chromatin are one route by which experience alters later behavior.",
(59,2): "Experience changes the male even when his fixed actions look the same.",
}
for (n, g), extra in ADD2.items():
    lead, sup = S[n][g - 1]
    S[n][g - 1] = (lead, sup + " " + extra)

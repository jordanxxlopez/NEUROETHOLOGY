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

FILL = []
def addsub(n, i, *texts):
    m, s = S[n][i]
    S[n][i] = (m, list(s) + list(texts))
    FILL.extend((n, t) for t in texts)

def dropx(n, text):
    for i, (m, s) in enumerate(S[n]):
        if text in s:
            S[n][i] = (m, [x for x in s if x != text]); return
    raise AssertionError((n, text))

# ---- FACT-CHECK CORRECTIONS ----
rep(53, "The fruit fly brain contains about **100,000** neurons.", "The adult fruit fly brain contains about **140,000** neurons.")
rep(53, "In grooming flies, the dirtiest high-priority body part gets cleaned first, and the fly moves on as each area becomes clean.", "In grooming flies, body parts higher in a priority order, such as the head, are cleaned first, and the fly moves on as each becomes clean.")
rep(56, "The electric fish were **more active at night**", "The electric fish **moved around more at night**")
rep(44, "Research on bats helped scientists understand how people learn this skill.", "Comparing the two helps scientists understand how the skill works.")
rep(45, "Bats echolocate by instinct, while people must **learn** the skill.", "Bats are born with the ability, while people must **learn** the skill.")

# ---- style and repetition fixes ----
rep(2, "Animals do remarkable things, and **neuroethology** asks", "Animals perform an enormous variety of behaviors, and **neuroethology** asks")
rep(3, "pictures that show how pitch changes over time.", "pictures of how pitch changes over time.")
rep(21, "Learning lets a bee keep visiting the most rewarding flowers.", "Learning allows a bee to keep visiting the most rewarding flowers.")
rep(24, "and it lets a bee head straight back home", "and it allows a bee to head straight back home")
rep(46, "Studying human echolocators has revealed something remarkable about the **brain**.", "Studying human echolocators has revealed how adaptable the **brain** is.")
rep(48, "which lets scientists watch many neurons at once.", "which allows scientists to watch many neurons at once.")
rep(52, "Three-dimensional tracking lets scientists follow each individual", "Three-dimensional tracking allows scientists to follow each individual")
rep(57, "Biologging lets scientists study social networks in wild animals.", "Biologging reveals the social networks of wild animals.")
rep(36, "This back-and-forth between field and lab is a hallmark of neuroethology.", "Measurements from the wild set the standard for laboratory stimuli.")
S[28][0] = (S[28][0][0], ["The \"how\" questions, about mechanism and development, are called **proximate** questions, and the \"why\" questions, about function and evolution, are called **ultimate** questions."])
rep(48, "A zebrafish larva's brain contains about **100,000** neurons.", "Larval zebrafish are only about **4 millimeters** long when scientists image their brains.")
rep(53, "The adult fruit fly brain contains about **140,000** neurons.", "A fly's brain is smaller than a **poppy seed**, yet it controls flight, courtship, learning and grooming.")

# ---- FILL: more introductory content ----
addsub(4, 0, "Most bats call at frequencies too high for humans to hear, called **ultrasound**.")
addsub(4, 2, "Some moths have ears on their bodies tuned to the frequencies of bat calls.")
addsub(5, 0, "Signals can be **sounds, colors, movements, smells** or even electric pulses.")
addsub(5, 1, "Frogs call by pushing air from their lungs over their **vocal cords**, using a **vocal sac** to make the sound louder.")
addsub(5, 2, "A signal works only if the receiver's senses can **detect** it.")
addsub(6, 2, "Sharks and rays also sense electricity, but they only receive signals and do not produce them.")
addsub(7, 0, "Navigation can involve the **sun, landmarks, smells, magnetic fields** and memory.")
addsub(7, 1, "Ants lay down **pheromones**, chemical signals, that mark paths for other workers.",
       "Workers carry the colony's young between chambers as conditions change.")
addsub(8, 0, "Green turtles return to the same nesting beaches **year after year**.")
addsub(8, 1, "Young turtles may learn the magnetic signature of their **home beach** soon after hatching.",
       "Birds also use the **stars** and the **sun** as compasses.")
addsub(9, 0, "Neuroethology combines tools from **biology, physiology, psychology** and **ecology**.")
addsub(9, 2, "The field asks how evolution has shaped nervous systems to fit each animal's way of life.")
addsub(10, 0, "Neurons communicate with electrical impulses and with chemical messengers called **neurotransmitters**.",
       "The point where two neurons meet is called a **synapse**.")
addsub(10, 2, "Neuroscience includes many subfields, such as molecular, cellular, cognitive and **systems** neuroscience.")
addsub(11, 0, "Early ethologists spent long hours watching animals in the wild before running any experiments.")
addsub(11, 2, "Ethologists study behaviors such as feeding, courtship, fighting, parenting and play.")
addsub(12, 0, "A behavior's **costs** can include energy, time and the risk of being eaten.")
addsub(12, 1, "Calling is costly for many frogs, using a great deal of **energy**.",
       "Loud calls can also attract **predators** such as bats.")
addsub(13, 2, "Comparative psychology has roots in experiments on rats, pigeons and primates in the early twentieth century.")
addsub(14, 2, "Animal cognition research has shown that crows, octopuses and bees can solve surprisingly complex problems.")
addsub(15, 0, "Rats move their whiskers back and forth many times per second to feel objects, a behavior called **whisking**.")
addsub(15, 2, "Studying the whole loop shows how animals **control** the information they receive.",
       "Sensing and acting are two halves of the same process.")
addsub(16, 0, "Darwin developed his ideas partly from observations made during his five-year voyage on the **HMS Beagle**.")
addsub(16, 1, "Darwin used the breeding of **domestic pigeons** and dogs as evidence that traits can change across generations.")
addsub(16, 2, "Females often choose mates based on displays, a process Darwin called **female choice**.")
addsub(17, 0, "Darwin collected observations from zookeepers, breeders and scientists around the world.")
addsub(17, 1, "Darwin also studied the expressions of his own children.",
       "Tail wagging, raised fur and bared teeth are all signals other dogs can read.")
addsub(17, 2, "Ethology later built on Darwin's method of comparing behavior across species.")
addsub(18, 0, "Von Uexküll described each animal as living inside its own \"bubble\" of perception.")
addsub(18, 2, "Dogs live in a world rich in **smells**, and bats in a world of **echoes**.")
addsub(19, 0, "Ghost sharks live at depths where almost no sunlight reaches.")
addsub(19, 2, "Electroreception has evolved several times in different groups of fish.",
       "The platypus can also sense electric fields with its bill.")
addsub(20, 0, "Pavlov's laboratory in St. Petersburg trained dogs using bells, metronomes and lights as signals.")
addsub(20, 1, "When the sound was later played **without** food again and again, the dogs gradually stopped salivating to it, a process called **extinction**.")
addsub(20, 2, "Pavlov's ideas influenced psychology, medicine and the treatment of fears and **phobias**.")
addsub(21, 0, "Researchers hold the bee gently in a small tube so that only its head and antennae can move.")
addsub(21, 1, "Bees remember good flowers and return to them again and again, a habit called **flower constancy**.")
addsub(21, 2, "Studying bee learning helps scientists find the brain areas that store memories, such as the **mushroom bodies**.")
addsub(22, 0, "Von Frisch was known for his patient, careful experiments with marked bees.")
addsub(22, 1, "Some scientists of the time argued that bees could not see color because flowers looked dull to them.")
addsub(22, 2, "Von Frisch also showed that bees can sense the **polarization** of light in the sky.")
addsub(23, 0, "A single dancer can recruit many bees to a rich patch of flowers.",
       "Bees that follow a dance often need several trips before they find the food.")
addsub(23, 1, "As the sun moves across the sky during the day, dancers **adjust** the angle of their dance.")
addsub(23, 2, "Von Frisch spent decades decoding the dance, publishing his full account in the 1940s and 1960s.")
addsub(24, 0, "Some experiments use **tunnels** and **barriers** to test how bees find their way.")
addsub(24, 1, "Bees also learn **landmarks** around their hive and along their routes.")
addsub(24, 2, "Bees are among the best-studied navigators in the animal kingdom.")
addsub(25, 0, "Lorenz grew up surrounded by animals at his family's home near Vienna.")
addsub(25, 1, "Young birds imprint on objects ranging from boxes and balls to people.")
addsub(25, 2, "Lorenz's popular books, such as *King Solomon's Ring*, brought animal behavior to a wide audience.")
addsub(26, 0, "Sensitive periods are found in many animals, including humans.")
addsub(26, 1, "Chicks can imprint on shapes, colors and even sounds.")
addsub(26, 2, "Imprinting shows how genes and experience work together during development.",
       "Lorenz called imprinting a special kind of learning because it is fast and lasting.")
addsub(27, 0, "Tinbergen was a skilled field naturalist who loved photographing and filming animals.")
addsub(27, 1, "A male stickleback also builds a nest and cares for the eggs.")
addsub(27, 2, "Tinbergen wrote *The Study of Instinct* in 1951, a classic book on animal behavior.")
addsub(28, 1, "Development also includes how hormones and genes shape behavior as an animal matures.")
addsub(28, 2, "Each question can be studied separately, but the answers fit together.",
       "Neuroethology focuses on mechanism while keeping the other three questions in view.")
addsub(29, 0, "The British physiologist **J. Z. Young** discovered the squid's giant axon in the 1930s.")
addsub(29, 1, "Human axons are usually less than a hundredth of a millimeter across.",
       "Scientists could see the giant axon with the naked eye.")
addsub(29, 2, "Hodgkin and Huxley's work was interrupted by the Second World War.")
addsub(30, 0, "Action potentials travel along axons at speeds of up to about **100 meters per second**.")
addsub(30, 1, "The membrane contains tiny pores called **ion channels** that open and close.",
       "Each type of channel lets through only certain ions.")
addsub(30, 2, "They shared the prize with **John Eccles**, who studied signaling between neurons.")
addsub(31, 0, "Bullock co-wrote a famous two-volume book on the nervous systems of **invertebrates**.")
addsub(31, 1, "Bullock encouraged scientists to study whichever animal best suited their question.",
       "He emphasized that brains are shaped by **evolution**.")
addsub(31, 2, "Electric fish live mainly in the rivers of **South America** and **Africa**.")
addsub(32, 0, "Electric fish use their fields to find food and to communicate with other fish.")
addsub(32, 1, "Each fish detects the difference between its own signal and its neighbor's.",
       "Walter Heiligenberg later traced the full neural circuit behind this behavior.")
addsub(32, 2, "The jamming avoidance response is still taught as a model of how brains compute.")
addsub(33, 0, "Lorenz was 70, Tinbergen 66 and von Frisch 87 when they received the prize.")
addsub(33, 1, "The Nobel committee noted that their work helped explain behavior in **humans** as well.",
       "Their research began decades before the prize, in the 1910s to the 1950s.")
addsub(33, 2, "The prize was awarded in the category of **physiology or medicine**, a sign that behavior had become part of biology.")
addsub(34, 0, "Early neuroethologists recorded from the brains of insects, fish, frogs and birds.")
addsub(34, 1, "Neuroethology research is published in journals such as the *Journal of Comparative Physiology A*.")
addsub(34, 2, "Peacock spiders are only a few millimeters long.",
       "Males combine colorful fans, leg waving and vibrations in their courtship displays.")
addsub(35, 0, "Behaviors can change when animals are moved into unfamiliar or artificial settings.")
addsub(35, 1, "Purple frogs have a pointed snout and stout limbs suited to **digging**.",
       "Their tadpoles develop in streams fed by the monsoon rains.")
addsub(35, 2, "Many animals are active only at certain times of day or year.")
addsub(36, 0, "Predators and prey are locked in a constant contest of detection and escape.")
addsub(36, 1, "Locusts form huge swarms that attract many birds of prey.",
       "A bird diving head-on creates the strongest looming signal.")
addsub(36, 2, "Realistic stimuli help ensure that laboratory findings apply in nature.")
addsub(37, 0, "Laboratory animals can be studied under the same conditions every time.")
addsub(37, 1, "The locust neuron fires faster and faster as the object grows larger on the screen.",
       "Its activity peaks just before the expected collision.")
addsub(37, 2, "Animals in the lab may behave differently because they are confined or stressed.",
       "Scientists therefore compare lab results with behavior in the wild.")
addsub(38, 0, "Many of the most famous discoveries in neuroethology came from unusual animals.")
addsub(38, 1, "Harriers fly low over fields, listening for the rustling of small animals.",
       "Owls have ears placed at different heights on their heads, which helps them locate sounds up and down.")
addsub(38, 2, "Convergent evolution also explains why bats and dolphins both echolocate.")
addsub(39, 0, "There are more than a million described species of animals.",
       "Each species has its own behaviors and its own nervous system.")
addsub(39, 1, "Some species keep prey in front of both eyes, while others keep it to one side.",
       "High-speed cameras reveal movements too fast for the human eye.")
addsub(39, 2, "Evolution often modifies existing circuits rather than building new ones from scratch.")
addsub(40, 0, "Model systems used in neuroethology include bats, owls, songbirds, crickets, fish and fruit flies.",
       "Each was chosen because it is especially good at some behavior.")
addsub(40, 1, "Zebrafish larvae hunt tiny swimming animals called **paramecia**.",
       "Their whole hunt fits easily within a camera's view.")
addsub(40, 2, "A good model system is easy to study, shows the behavior clearly and has an accessible nervous system.")
addsub(41, 0, "Simple stimuli allow scientists to test one feature at a time.",
       "Small spots look like prey, while large spots look like predators.")
addsub(41, 1, "Holding the head still allows brain imaging during the hunt.",
       "The larva still turns its eyes and flicks its tail as if real prey were present.")
addsub(41, 2, "Virtual experiments are powerful tools when they are checked against natural behavior.",
       "Each method answers different questions.")
addsub(42, 0, "Expectations can speed up behavior but can also lead to **mistakes**.",
       "Animals constantly balance memory against new information.")
addsub(42, 1, "In darkness, the bats had more trouble finding a moved perch.",
       "In the light, their eyes helped them correct the mistake.")
addsub(42, 2, "Attention determines which information reaches an animal's decisions.")
addsub(43, 0, "Scientists record animal paths with cameras to analyze speed and turning.",
       "Slowing down often signals that an animal is uncertain.")
addsub(43, 1, "Desert ants forage alone across hot ground far from the nest.",
       "They use the sun, landmarks and the distance they have walked to find their way.")
addsub(43, 2, "Behavioral experiments are often the first step toward studying the brain.")
addsub(44, 0, "Studies of animal learning helped explain human memory and learning.",
       "Studies of animal hearing helped explain human hearing.")
addsub(44, 2, "Animal research has also led to medical advances for the nervous system.")
addsub(45, 0, "Echolocators improve with **practice**.",
       "Some people learn to echolocate in only a few weeks of training.")
addsub(45, 1, "Objects behind the head are hardest to detect because most of the click travels forward.")
addsub(45, 2, "Dolphins and whales also adjust their clicks during difficult tasks.",
       "Adjusting sound to the task is a shared feature of echolocation.")
addsub(46, 2, "Plasticity allows people to recover some abilities after brain injury.")
addsub(47, 0, "Neurons communicate with brief electrical signals that electrodes can detect.")
addsub(47, 1, "Electrodes can record from a single neuron or from many neurons at once.",
       "Some electrodes are thinner than a human hair.")
addsub(47, 2, "Recordings in moving animals show how the brain works during natural behavior.")
addsub(48, 0, "Calcium imaging was first developed in the 1980s and has improved greatly since then.",
       "Modern indicators can detect activity in hundreds or thousands of neurons at once.")
addsub(48, 1, "Some systems can image a fish's brain while it swims freely.",
       "Imaging reveals how activity spreads across the brain during behavior.")
addsub(48, 2, "Many experiments combine both methods.")
addsub(49, 0, "Several cameras can film the animal from different angles at the same time.",
       "Matching every video frame to the brain recording is essential.")
addsub(49, 2, "Neural manipulation provides those tests.")
addsub(50, 0, "Computers can measure an animal's speed, posture and every turn it makes.")
addsub(50, 1, "Machine learning means computers learn patterns from examples.")
addsub(50, 2, "Computational methods can also sort behavior into categories automatically.")
addsub(51, 0, "Tracking an animal across a whole landscape is one of the hardest problems in behavior research.",
       "A camera close to the ant sees detail but covers only a small area.")
addsub(51, 1, "Stones and other ground features serve as fixed reference points.",
       "Overlapping frames are joined like the pieces of a panorama.")
addsub(51, 2, "These methods are also used to track animals in fields and forests.")
addsub(52, 0, "Fish schools and bird flocks can contain thousands of individuals.",
       "Computers must follow each animal frame by frame.")
addsub(52, 1, "Three-dimensional tracking is also used to follow flying birds and bats.",
       "Scientists combine the views using geometry.")
addsub(52, 2, "Collective behavior includes the movements of schools, swarms and flocks.",
       "Individuals in a group respond to their nearest neighbors.")
addsub(53, 0, "Flies clean themselves after picking up dust or pollen.")
addsub(53, 1, "Animals constantly choose among actions that compete for the same body parts.")
addsub(53, 2, "Fly genetics allows scientists to turn individual types of neurons on and off.")
addsub(54, 0, "Scientists can also silence neurons to see which behaviors stop.",
       "Turning neurons on tests what they can make happen.")
addsub(54, 1, "The light-sensitive proteins come from tiny algae and microbes.",
       "Light is delivered through the skin or through thin optical fibers.")
addsub(54, 2, "Optogenetics has been used in worms, flies, fish, mice and monkeys.")
addsub(55, 0, "Animals can react to the heat, sound or brightness of a stimulus.",
       "Each possible side effect needs its own control.")
addsub(55, 1, "The control flies walked and turned normally at other times.",
       "The turning was linked to the flashes only in experimental flies.")
addsub(55, 2, "A well-designed control makes the result convincing to other scientists.",
       "Controls separate real effects from coincidences.")
addsub(56, 0, "Many behaviors only appear under natural conditions such as darkness, weather or predators.",
       "Field equipment must work for long periods outdoors.")
addsub(56, 1, "Electric fish produce pulses all day and night.",
       "The electrodes detected each fish's position from the strength of its signal.")
addsub(56, 2, "Field studies also show how animals use their habitats.",
       "Thick plant mats give fish shelter from predators.")
addsub(57, 0, "Devices must be small and light so they do not disturb the animal.",
       "Data can be stored on the device or sent to a receiver.")
addsub(57, 1, "Vampire bats feed on the blood of other animals at night.",
       "The tags recorded encounters even inside the dark roost.")
addsub(57, 2, "Social bonds help bats survive nights when they fail to feed.",
       "Biologging reveals behaviors that no observer could see directly.")
addsub(58, 0, "Recorders are attached with harnesses or small clips that fall off later.")
addsub(58, 1, "Cuckoo chicks are raised by other birds as their own.",
       "Crow helpers are often older offspring that stay with their family.")
addsub(58, 2, "Automatic analysis saves researchers thousands of hours of listening.")
addsub(59, 0, "Animal-borne cameras have revealed hunting, mating and social behaviors never seen before.")
addsub(59, 1, "Depth recorders showed how deep each penguin dived.",
       "Penguins can dive to depths of tens of meters.")
addsub(59, 2, "Their food supply is threatened by **overfishing** and changing oceans.")

rep(30, "Each type of channel lets through only certain ions.", "Each type of channel passes only certain ions.")
rep(51, "Desert ants forage alone across hot, open ground.", "Desert ants are among the fastest-running insects.")
rep(44, "Studies of animal hearing helped explain human hearing.", "Research on owl and bat hearing revealed how brains locate sounds.")
# ---- final fill top-ups (main-text extensions, not tracked as fill) ----
rep(48, "glow brighter when calcium levels rise.", "glow brighter when calcium levels rise. The brighter a neuron glows, the more active it is.")
rep(48, "but it shows activity across **many brain regions** at the same time.", "but it shows activity across **many brain regions** at the same time. Scientists choose the method that best fits their question.")
rep(32, "It showed that the neuroethological approach could work.", "It showed that the neuroethological approach could work. Scientists traced each step, from the sense organs in the skin to the brain cells that control the electric organ.")
rep(38, "enlarged brain areas for processing **sound**.", "enlarged brain areas for processing **sound**. These features help both kinds of bird find prey they cannot see.")
S[55][0] = (S[55][0][0], list(S[55][0][1]) + ["Light can also slightly warm the tissue it reaches."])
rep(32, "Scientists traced each step, from the sense organs in the skin to the brain cells that control the electric organ.", "Scientists traced each step, from sense organs in the skin to the cells that drive the electric organ.")
S[32][2] = (S[32][2][0], [x for x in S[32][2][1] if not x.startswith("Electric fish remain important")])
# ---- fact-check hedges on fill sentences ----
rep(33, "The Nobel committee noted that their work helped explain behavior in **humans** as well.", "Their discoveries also shaped how scientists think about **human** behavior.")
rep(45, "Some people learn to echolocate in only a few weeks of training.", "In one study, blind and sighted beginners learned basic echolocation in about **ten weeks** of training.")
rep(45, "In one study, blind and sighted beginners learned basic echolocation in about **ten weeks** of training.", "In one study, beginners learned basic echolocation in about **ten weeks**.")

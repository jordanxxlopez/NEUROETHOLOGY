# Lecture 2 scaffolded, Version 3: content-first teaching. Every sentence teaches biology
# (behavior, animal, brain, mechanism); studies appear as a short clause of evidence.
# No method walkthroughs, no evidence-logic sentences, no wrap-up closers, no limitations.

TITLES = {
    4: "Males respond to features, not whole fish",
    8: "A rival's threat movement intimidates neighbors",
    13: "Sign-stimulus responses need no social experience",
    15: "An outside egg draws a gradual approach",
    19: "Many object shapes can start retrieval",
    22: "Bill corrections follow the egg's sideways slip",
    24: "Egg retrieval has a fixed core and a feedback-guided part",
    27: "Object weight shows a preset level of force",
    32: "Retrieval fatigue is specific to one movement",
    36: "From stickleback behavior to its brain",
    38: "Genes can be delivered into the adult fish brain",
    39: "Fluorescent reporters mark where a delivered gene is active",
    40: "Promoters set when a delivered gene turns on",
    49: "Aggression varies widely between individual males",
    50: "Brain injection effects fade within hours",
    51: "A five-minute intrusion reshapes brain gene expression",
    55: "Transcription factors coordinate waves of gene expression",
    56: "Changing a gene reveals its role in behavior",
}

S = {}

S[2] = [
("In the breeding season, the male three-spined stickleback, *Gasterosteus aculeatus*, becomes territorial.",
 "He claims a patch of bottom, builds a nest in it, and drives other males away. When a female ready to spawn arrives, he leads her to the nest entrance. A **territory** is the area a male defends against intruders, and holding one is what allows him to breed."),
("At the same time, his body changes color.",
 "Breeding males develop a bright red throat and belly. Other breeding males respond strongly to that red underside, so the color works as a **releaser**, a feature that sets off a particular response. A rival's threatening posture adds a second signal on top of the color."),
("Whether a male attacks depends on more than the rival's appearance.",
 "The same red rival draws an attack from a male on his own territory and a retreat from a male on foreign ground. The male's breeding condition and his position relative to his nest set what the red signal does. Color, internal state and location all shape the strength of his response."),
]

S[3] = [
("A **sign stimulus** is a simple feature that releases a whole behavior.",
 "For a territorial male stickleback, the sign stimulus for attack is a red underside. In Tinbergen's experiments, a crude lump painted red below drew a full attack. A carefully shaped, realistic stickleback without red drew far less."),
("The male's attack system attends to color far more than to body shape.",
 "Outline, fins and eyes count for little once a red belly is present. Only breeding males carry that red, so it reliably marks a competitor during the season when territories are held. Reacting to one reliable feature allows a male to respond quickly without inspecting the whole intruder."),
("Sign stimuli tend to be simple, conspicuous and tied to one kind of animal.",
 "A bright patch of color stands out against the water and the bottom. Because the feature belongs to rivals in breeding condition, responding to it aims aggression at the right targets. Crude dummies work for the same reason: they carry the one feature the male uses."),
]

S[4] = [
("A territorial male reacts to a few features of a rival instead of the whole animal.",
 "Tinbergen's dummies ranged from dead sticklebacks to rough wooden shapes, painted red or left neutral. Red-bellied dummies drew strong attacks whatever their outline. Neutral dummies drew weak attacks even when they closely resembled a real fish."),
("Which features count depends on the action the male is performing.",
 "Ventral color drives attack, while a swollen belly or an upright posture drives courtship. A single real fish carries all of these features at once. The male's nervous system picks out the subset that matters for the behavior under way."),
("Responding to features makes behavior fast and predictable.",
 "A male needs no detailed recognition of an individual rival to start an attack. A red belly inside his territory is enough to set off the whole aggressive sequence. Speed matters here, because a natural territory can receive up to 76 intrusions an hour."),
]

S[5] = [
("The same red belly produces opposite behavior in different places.",
 "A male inside his own territory attacks a red-bellied rival. A male outside his territory retreats from the same feature. Territorial position decides whether red releases attack or withdrawal."),
("Red works as a trigger for owners and as a deterrent for intruders.",
 "Red dummies placed in occupied territories drew attacks from the owners. The same dummies kept neighboring males from crossing into the area. Neutral dummies had little effect in either role."),
("The meaning of a sign stimulus depends on the receiver's situation.",
 "The red belly carries no fixed motor command of its own. The male's position relative to his nest sets which action it releases. Owners fight and neighbors hold back, which keeps territorial boundaries stable."),
]

S[6] = [
("When a territory owner disappears, a neighboring male moves in quickly.",
 "Ground near a nest site is valuable, so neighbors expand into any space that opens up. A red-bellied dummy left in the vacant territory markedly delayed this takeover. A neutral dummy barely slowed the neighbor at all."),
("The red belly by itself signals that a territory is occupied.",
 "A neighbor holds back from a red-bellied dummy in the same way it holds back from a real owner. Color, rather than the presence of an object, produced the delay. An owner advertises his claim continuously through his coloration."),
("Deterrence and attack are two effects of one signal.",
 "The owner's red belly provokes intruders that come close and keeps more distant neighbors out. One color pattern maintains the territory from both sides of its border. Neighbors respond to the color before any contact takes place."),
]

S[7] = [
("A **threat display** is a signal a male directs at a rival during a contest.",
 "In the stickleback threat posture, the male stands nearly vertical with his head down and his broad side toward the rival. He thrusts his snout toward the bottom. On the side facing his opponent, he raises his ventral spine."),
("Posture is a second sign stimulus that adds to color.",
 "Dummies held in the head-down threat posture affected owners and neighbors more than dummies held horizontally. The posture worked whether the dummy's belly was red or neutral. A rival's body orientation carries information beyond its color."),
("Several sign stimuli act within one encounter.",
 "A rival signals through his red belly, his posture and his raised spine at the same moment. Each feature raises the strength of the response it releases. A male facing a full display meets the strongest combination of signals."),
]

S[8] = [
("A live owner intimidates neighbors more when he can perform his threat movement.",
 "Held in a wide glass tube, a resident male could tilt into the head-down threat posture, and neighbors were strongly intimidated. Held in a narrow tube, he stayed horizontal, and neighbors were far less deterred. The fish, his colors and his presence were identical in both cases."),
("The movement of the display carries much of its signal value.",
 "A neighbor reads what a rival does as well as what color he is. The head-down tilt signals that the owner is ready to fight. Restricting that single movement weakened the effect of an otherwise complete rival."),
("A threat display communicates readiness to attack before any contact happens.",
 "A neighbor that withdraws at the sight of a tilting owner avoids an escalated fight. The owner keeps his territory without spending energy or risking injury. Displays of this kind allow territorial animals to settle many disputes by signal."),
]

S[9] = [
("**Heterogeneous summation** is the adding of different sign stimuli within one response.",
 "Red color and the head-down threat posture each contribute to the male's response, and their effects add. The more of these features a rival shows, the stronger the reaction. The adding is simultaneous: different stimuli combine at the same moment."),
("Responses built by summation are **graded** rather than all-or-none.",
 "Removing any single feature weakens the reaction by a similar amount, whichever feature is missing. A neutral dummy in threat posture and a red dummy held horizontally each intimidate a rival, and a dummy with both intimidates most. A female responds the same way to a courting male, reacting most to one that shows both the red belly and the zigzag dance."),
("Internal state adds into the same sum.",
 "Motivation acts as one more contributor alongside the external features. A strongly motivated fish reacts even to a poor dummy, while a weakly motivated fish may ignore a good one. The response at any moment reflects what the rival shows plus how ready the fish is to act."),
]

S[10] = [
("**Courtship leading** is the male's movement that guides a ready female to the nest entrance.",
 "A receptive female holds her body tilted head-up. That upright posture is the sign stimulus for leading: a dummy held head-up draws leading even when it looks little like a female stickleback. Dead fish of another species also draw leading when held in the female's posture."),
("Turning the same object changes the action it releases.",
 "A dummy held head-down draws attack, and the same dummy held head-up draws courtship leading. Body angle decides between fighting and mating. The male reads a rival's tilt and a female's tilt as two different signals."),
("Head-down and head-up postures carry opposite social meanings.",
 "Head-down belongs to an aggressive male ready to fight, and head-up belongs to a female ready to spawn. A breeding male switches between attack and courtship according to the posture he sees. One visual feature, body angle, sorts rivals from mates."),
]

S[11] = [
("A **gravid** female carries ripe eggs, which swell her abdomen.",
 "That swollen belly is the sign stimulus that draws courtship from a breeding male. A crude dummy with a swollen underside drew courtship, while a realistic dead fish with a normal belly drew little. Ripe eggs make a female visibly different in shape from a male."),
("The swollen shape works regardless of the animal carrying it.",
 "A male that was overfed until his abdomen swelled drew courtship from other males. The courting male responds to the shape itself rather than to the sex of the fish. Abdominal fullness marks a fish as ready to spawn."),
("Each breeding behavior uses its own feature.",
 "A red belly releases attack, an upright posture releases leading, and a swollen abdomen releases courtship. Body shape matters little for attack yet matters a great deal for courtship. The male's responses are tuned feature by feature to the task each behavior serves."),
]

S[12] = [
("A **releasing mechanism** links one action to the few sign stimuli that set it off.",
 "Tinbergen placed releasing mechanisms in reactions rather than in objects. Over a single courtship, a female responds to the same male through different features at each step. To her, a mate is several stimuli in turn, one for each action."),
("The female's spawning sequence passes from vision to touch.",
 "The sight of a red male draws her toward the nest. Inside the nest she spawns after repeated snout thrusts against the base of her tail, and a glass rod producing the same trembling works as well as the male. The male then fertilizes the eggs in response to chemical cues from them."),
("Different actions of one animal draw on different senses.",
 "Sticklebacks find food by sight and ignore food extracts that attract many other fish. The male's fertilizing response, in contrast, depends on chemical cues. Each releasing mechanism uses the sense and features that best mark the right moment for its action."),
]

S[13] = [
("A male stickleback reared alone responds correctly to sign stimuli the first time he meets them.",
 "Raised without ever seeing another stickleback, an isolated male built a nest when he reached breeding condition. He attacked red-bellied dummies, reacted to threat posture, led upright dummies and courted swollen ones. His responses matched those of males raised in groups."),
("These responses are **innate** in Tinbergen's sense: they appear without social experience.",
 "The link between each sign stimulus and its action is in place before any encounter with a rival or mate. A first-time breeder can defend a territory and court a female without practice. Breeding condition, marked by nest building, switches these built-in responses on."),
("Built-in responses work from the first breeding season.",
 "A male has to recognize rivals and mates at once, with no time to learn them by trial. Simple, reliable features such as a red belly or a swollen abdomen can be wired into the nervous system ahead of experience. Growth and contact with the physical surroundings still shape the maturing fish."),
]

S[14] = [
("A **fixed action pattern** is a stereotyped movement sequence that runs in nearly the same form each time it is released.",
 "Egg retrieval in the graylag goose, *Anser anser*, is a classic example described by Lorenz and Tinbergen. When an egg rolls out of the nest, the goose stretches her neck toward it and touches it with the bill. She then reaches over the far side of the egg and draws head and neck back toward her breast."),
("Drawing the neck inward rolls the egg back into the nest.",
 "The bill guides the egg along the ground, up over the nest rim, and into the clutch. As the egg wobbles, small side-to-side movements of the bill keep it from slipping away. The inward pull looks the same on every retrieval, while the sideways movements change with each wobble."),
("Egg retrieval combines a fixed inward roll with steering corrections.",
 "The inward roll is the fixed action pattern itself. The side-to-side movements are corrections guided by touch from the egg. The two parts run at the same time under different kinds of control."),
]

S[15] = [
("Retrieval begins slowly.",
 "A goose first glances at an egg outside the nest, then fixes her gaze on it, then makes small incomplete head movements. After this build-up she extends her neck fully toward the egg. The stretched posture can last many seconds before she rises to reach it."),
("**Appetitive behavior** brings an animal into the situation where a specific action can occur.",
 "The goose's looking and stretching are appetitive behavior for retrieval. She approaches carefully and tries to reach the egg while staying close to the nest. Contact between bill and egg ends the appetitive phase."),
("Approach, initiation and execution are distinct phases of the behavior.",
 "Each phase has its own trigger and its own timing. The visual approach can stall or proceed before any rolling begins. Once the bill touches the egg and the roll starts, the movement runs in its stereotyped form."),
]

S[16] = [
("The goose approaches a wide range of objects and rolls a much narrower set.",
 "Any smooth object with a roughly continuous outline can draw the neck extension. Once the bill touches the object, its surface decides what happens next. Vision is broad in what it accepts, and touch is strict."),
("Touch at the bill sorts objects into rolling, rejecting and eating.",
 "A rubber toy and a balloon blown up to egg size drew approach and were abandoned after a light touch. A hard-boiled, peeled duck egg was eaten after the same touch. The hard, smooth shell of a real egg is what keeps the roll going."),
("**Tactile information**, gained through contact, completes the decision that vision begins.",
 "Vision brings the bill to a candidate egg, and touch confirms or rejects it. The goose uses two senses in sequence, each with its own standard. A hard shell, felt by the bill, is the final sign stimulus for rolling."),
]

S[17] = [
("An exposed edge switches the goose from rolling to nibbling.",
 "An open wooden cube was rolled until its opening faced up, and then the goose nibbled the rim. Attachments on a wooden toy and paper fringes on a cardboard egg drew the same nibbling. The smooth closed edges of an ordinary cube left the roll undisturbed."),
("Nibbling is aimed at features that stick out from an egg-shaped object.",
 "A rim or fringe on an otherwise egg-like object is the sign stimulus. Lorenz and Tinbergen linked this nibbling to the removal of broken eggs from the nest. A cracked egg presents exposed shell edges, which the goose attacks with her bill."),
("A **response switch** is a change from one action to another as new stimulus information arrives.",
 "The goose updates her choice of action during the movement itself. A single approach can end in rolling or in nibbling, depending on what the bill meets. Behavior is selected continuously as features appear."),
]

S[18] = [
("Egg retrieval is a **chain** of actions, each releasing the next.",
 "The sight of a rounded object releases orientation and neck extension. Neck extension brings the bill into contact with the object. Contact delivers the touch that releases rolling, rejection, eating or nibbling."),
("Each link of the chain has its own sign stimulus.",
 "Visual sign stimuli are broad: a smooth, continuous outline starts the approach. Tactile sign stimuli at the bill are strict and decide how the act ends. A rubber toy passes the visual link and fails the tactile one, while an open cube passes both until its rim appears."),
("Chaining allows one approach to serve several outcomes.",
 "The goose commits to approaching before she knows exactly what the object is. Contact then directs the same neck extension into the action that fits. Chains of this kind build complex behavior out of simple, stimulus-triggered steps."),
]

S[19] = [
("Early in incubation, a goose retrieves a wide variety of objects.",
 "Wooden cubes were pushed back toward the nest, and cylinders were accepted as well. Object color made little difference. Close resemblance to a real egg was unnecessary for the roll."),
("Very large and very small objects create mechanical problems.",
 "An oversized object is hard to hold between neck and bill, and a tiny one is hard to control. These mechanical difficulties decide whether a retrieval succeeds. Object size acts on the movement as well as on recognition."),
("Each species and each action has its own sign stimuli.",
 "Red is the key feature for stickleback attack, while color plays little part in goose retrieval. Retrieval relies instead on a rounded, smooth outline and a hard surface. The features that matter are those that mark the right target for each behavior."),
]

S[20] = [
("The **sagittal plane** divides the body into left and right halves.",
 "The goose's inward roll runs along this midline plane. The steering movements of the bill run sideways, across it. The two components move in different directions as well as under different controls."),
("The sideways corrections grow with the egg's sideways slip.",
 "When the egg wanders more, especially as it climbs the nest rim, the bill moves farther to the side. The direction and size of each correction follow the egg's movement moment by moment. The inward roll keeps the same form throughout."),
("A **taxis** is an orientation movement steered by ongoing sensory input.",
 "The sideways corrections are a taxis guided by touch at the bill. The inward roll is the centrally coordinated fixed action pattern. Egg retrieval runs a steered taxis on top of a preset movement."),
]

S[21] = [
("If the egg slips away, the inward roll keeps going.",
 "The goose's head and neck continue back toward her breast with nothing under the bill. The same empty roll followed the sudden escape of an oversized artificial egg. Once started, the roll runs to its end."),
("The sideways corrections stop as soon as the egg is gone.",
 "With no egg to stabilize, the bill stops moving side to side. The head travels straight back along the midline. Losing the egg removes one component of the behavior and leaves the other running."),
("The inward roll is an **open-loop** movement.",
 "An open-loop movement runs to completion without using ongoing feedback. The roll is produced by a central program in the nervous system. The steering corrections, in contrast, depend moment by moment on contact with the egg."),
]

S[22] = [
("When a rolled object veers sideways, the bill follows it.",
 "A plaster cylinder touched away from its center often slid off to one side. Each time it veered, the goose's bill moved in the same direction to recover it. The direction of each correction matched the direction of the slip."),
("The corrections are timed to the object's own movement.",
 "With a cylinder, the bill movements came at different moments than with a normal egg, matching the cylinder's path. The goose adjusts the timing as well as the direction of each correction. The steering system tracks whatever the object does."),
("Steering by touch keeps an unpredictable object on course.",
 "An egg wobbles differently on every retrieval, depending on the ground and the shape of the nest. A taxis guided by touch absorbs this variation while the underlying roll stays the same. Steering and rolling divide the task between them."),
]

S[23] = [
("A stable object removes the need for steering.",
 "A small, light wooden cube sits flat on the ground without rolling to the side. It can rest on one face against both sides of the lower bill. The goose pushed such a cube straight to the nest."),
("With a cube, the inward roll appears without any sideways corrections.",
 "The roll ran in its usual form. The side-to-side bill movements that a wobbling egg calls for were absent. Corrections appear when the object wanders and vanish when it stays put."),
("The goose steers in proportion to what the object requires.",
 "An egg that wobbles a lot draws large corrections, and a cube that holds still draws none. The roll itself is identical in both cases. Steering is added on top of the roll as each moment demands."),
]

S[24] = [
("Egg retrieval contains two components with different controls.",
 "The inward roll is a preset program that runs once started. The sideways corrections are steered continuously by touch. When an egg is lost, the roll continues and the corrections stop, and when a stable cube is rolled, the roll runs and the corrections never appear."),
("**Closed-loop control** adjusts a movement continuously from feedback.",
 "The sideways corrections are closed-loop: each one follows the egg's latest deviation. Information from the bill flows into the nervous system and back out to the neck muscles throughout the movement. The size and direction of each correction come from that loop."),
("**Open-loop control** runs a movement from a central plan without waiting for feedback.",
 "The inward roll is open-loop: it proceeds whether or not an egg is present. Its form is set before it begins. A single act can contain both kinds of control, each handling a different part of the task."),
]

S[25] = [
("An oversized egg needs a different neck curve than the goose produces.",
 "The bill met a large cardboard egg at a poor angle and slipped. The object then became wedged between bill and breast. The goose kept making her usual neck movement instead of reshaping it."),
("Stalled retrievals end without the usual nest-settling movement.",
 "Some attempts stopped with the goose standing upright and the egg stuck in front of her. A successful retrieval is normally followed by settling back onto the clutch. The oversized egg attracted the goose yet could not be moved with the standard roll."),
("**Motor flexibility** is the ability to reshape a movement for new demands.",
 "The goose's inward roll has little motor flexibility. Its shape is tuned to the size of a normal goose egg. When an object departs from that size, the roll runs in its standard form and the retrieval jams."),
]

S[26] = [
("Sometimes an oversized egg squirts out sideways instead of jamming.",
 "Film of these retrievals records a brief sideways bill movement as contact is lost. Four frames later, the inward roll continues with nothing under the bill. The head travels all the way back to the clutch."),
("The goose then shuffles the eggs in her nest and settles onto them.",
 "The artificial egg stays outside, where it escaped. Her behavior proceeds through the usual ending of a retrieval. The whole sequence completes even though its goal was missed."),
("A movement sequence and its outcome are distinct.",
 "Once triggered, the nervous system produces the full roll and the settling that follows. Whether the egg actually arrives depends on the physical world. Fixed action patterns run to completion according to their trigger, independent of their result."),
]

S[27] = [
("The goose uses nearly the same force whatever the object weighs.",
 "A very light cube was lifted toward the breast late in the roll. A slightly too-heavy object could stop retrieval, even though the goose's neck is strong in other activities. Force stays close to the amount needed for a real egg."),
("The roll's muscle activity is tuned to an ordinary egg.",
 "Lorenz and Tinbergen proposed that the coordinated muscle pattern is set for egg weight rather than scaled to each load. They allowed for a small influence of contact on **muscle tone**, the steady muscle activity that supports posture. Most of the force pattern is fixed in advance."),
("A preset force works because real eggs vary little.",
 "Goose eggs in a clutch are similar in weight. A force tuned to that weight succeeds on nearly every natural retrieval. Heavier or lighter objects reveal the preset because they fall outside the natural range."),
]

S[28] = [
("The inward roll is shaped for a goose sitting at the nest rim.",
 "The final upward part of the movement lifts the egg over the rim. In a normal nest, that lift comes at the right point along the egg's path. The experimental nests, built of pine needles, were lower and gentler than natural ones."),
("When an egg lies very close, the lift comes too late.",
 "A goose reaching for a nearby egg sits farther back, so the upward lift happens after the egg has already crossed the rim. Eggs were sometimes raised and balanced for several seconds before falling onto the clutch. Occasionally the falling egg cracked another egg."),
("A fixed movement succeeds when the surroundings match what it is tuned for.",
 "Nest shape and egg position decide whether the preset lift lands the egg cleanly. Eggs that roll out of a natural nest usually come to rest just beyond the rim. The roll is matched to that common situation."),
]

S[29] = [
("A movement that runs without feedback is fast and repeatable.",
 "No sensory signal needs to travel to the brain and back before each part of the roll. Every correction based on touch costs time on each cycle. A central program avoids that delay."),
("Preset movements misfire when conditions are unusual.",
 "The goose keeps her usual force for a heavy object, her usual neck curve for an oversized egg, and her usual lift for an egg already past the rim. Each misfire reflects one setting of the program: force, curvature or timing. Each setting matches a normal egg in a normal nest."),
("Egg retrieval assigns each part of the task the control that suits it.",
 "The inward pull, which rarely needs to change, runs on a preset program. The sideways wobble, which changes on every retrieval, is handled by feedback. Speed comes from the program, and accuracy comes from the steering."),
]

S[30] = [
("Repeated retrievals wear down the rolling response.",
 "When eggs were placed outside the nest again and again, the goose soon stopped rolling them. She still looked at each egg and stretched her neck toward it. Orientation persisted while the roll faded."),
("**Response-specific fatigue** is a drop in readiness for one particular action after it is repeated.",
 "The goose's readiness to roll fell, while her responsiveness to the egg as a stimulus remained. Eggs were offered far more often than they would leave a nest naturally. At this rate of repetition, the roll gave out long before the approach."),
("Each action has its own readiness.",
 "Approach and execution draw on separate stores of readiness. A goose can be ready to look at an egg and unready to roll it. Lorenz and Tinbergen described this fatigue as specific to the movement rather than to the goose as a whole."),
]

S[31] = [
("After repeated retrievals, the goose can replace the roll with a different movement.",
 "She stretched her neck toward a real egg and then performed the movement used to place nest material behind her. This nest-building action left the egg where it was. The egg still drew her attention and her neck extension."),
("A **displacement action** appears in a context where its usual function does not fit.",
 "Tucking nest material behind the body belongs to nest care, not to egg rescue. Lorenz and Tinbergen proposed that another ready action took the place of the unavailable roll. Displacement actions often appear when a released behavior is blocked."),
("The substitute movement uses the same neck that performs the roll.",
 "The muscles and joints are the same in both movements. What changed is which motor program the nervous system ran. Lorenz and Tinbergen attributed the switch to competition between actions for expression."),
]

S[32] = [
("Three processes can weaken a repeated response.",
 "**Sensory adaptation** is a drop in receptor sensitivity to a lasting stimulus. **Muscle fatigue** is a drop in force from overused muscle. **Habituation** is a learned waning of response to a stimulus that proves unimportant."),
("The goose's fatigue is neither sensory adaptation nor muscle fatigue.",
 "She kept looking at the egg and stretching toward it, so her senses still detected it. Her neck still performed the nest-material movement, so her muscles still worked. Her readiness to perform the roll was what had dropped."),
("Tinbergen treated internal readiness as a contributor that adds to the external stimulus.",
 "Each retrieval lowers the internal contribution for rolling. The same egg then falls below threshold for the roll while staying above threshold for orientation. Another movement can take the roll's place at that point."),
]

S[33] = [
("A goose becomes choosier about what she retrieves as incubation goes on.",
 "Early on she rolled many substitute objects. Around mid-incubation, after a break of several days, she stopped retrieving substitutes she had accepted before. Even a small intact hen's egg failed to release the roll, while her own goose eggs still did."),
("The rolling movement stayed the same while its range of triggers shrank.",
 "Real goose eggs continued to be rolled in the normal way. Lorenz and Tinbergen attributed the narrowing to the goose's individual experience with eggs. Her nervous system came to accept a smaller set of objects as eggs."),
("**Stimulus selectivity** is the range of features that release a response.",
 "Selectivity can change while the motor pattern stays fixed. A goose starts with a broad standard that accepts almost any rounded object and narrows it toward real eggs. Recognition of the target and the motor program develop on separate schedules."),
]

S[34] = [
("Exposed shell edges release vigorous nibbling.",
 "Eggs from an incubator that were starting to hatch were placed under the goose. She bit hard at the open shell margins. The eggs had to be removed to protect the chicks."),
("Two days later, when her own chicks hatched, the nibbling was gone.",
 "She attended to the hatching eggs and touched them gently. Even shell openings held directly in front of her drew no biting. The same feature, an exposed edge, now drew care instead of attack."),
("**State-dependent response selection** means one stimulus releases different actions as the animal's condition changes.",
 "The goose's state shifts as hatching approaches. Lorenz and Tinbergen proposed that sounds from the hatching eggs drive this shift. The change protects her own chicks at the moment their shells break open."),
]

S[35] = [
("An **innate** response appears without a particular kind of experience.",
 "A stickleback raised alone still attacked red bellies and courted swollen ones. Experience can later reshape such a response. Emergence without experience and later modification by experience are both parts of development."),
("In the goose, the triggers for fixed movements change over the breeding cycle.",
 "Acceptance narrowed to real goose eggs during incubation. Nibbling of shell edges disappeared as the goose's own chicks hatched. The rolling and nibbling movements themselves stayed the same."),
("Learning and changing internal state both narrow selectivity.",
 "Repeated encounters with eggs teach a goose what her own eggs are like. Motivation matters too: Tinbergen noted that a highly motivated animal accepts poor dummies. As readiness falls during incubation, the goose becomes more selective about what she rolls."),
]

S[36] = [
("A **neural circuit** is a connected set of neurons that processes information or produces behavior.",
 "The sign stimuli of the stickleback act through circuits in its brain. Modern work on the same species reaches into the brain to change how strongly males fight. James and Bell developed a way to deliver genes directly into the brains of adult sticklebacks."),
("The stickleback **diencephalon** lies just beneath a thin skull.",
 "This central forebrain region is visible through the skull and can be reached with a fine needle. In front of it lies the **telencephalon**, the anterior forebrain. Both regions take part in social behavior."),
("Molecules in these regions set the strength of aggression.",
 "Peptides and the enzymes that process neurotransmitters in the forebrain change how readily a male attacks. Raising or lowering these signals shifts a male's aggression toward an intruder. The territorial behavior Tinbergen described traces back to chemical signaling in specific brain regions."),
]

S[37] = [
("The diencephalon contains the **hypothalamus**, which connects the brain to the hormonal system.",
 "The hypothalamus controls the pituitary gland, which regulates hormone release from glands throughout the body. In fish, the stress axis runs from hypothalamus to pituitary to the **interrenal tissue**, the fish counterpart of the adrenal gland. Social events change hormone levels through this pathway."),
("**Vasotocin** neurons sit mainly in the preoptic area and ventral hypothalamus.",
 "Vasotocin is the fish member of the vasopressin family of peptides. These neurons help regulate the stress-hormone axis. Vasotocin also acts within the brain on social behavior, including aggression."),
("The telencephalon contains the fish homolog of the **hippocampus**.",
 "The hippocampus supports spatial learning, and a territorial male must remember where his nest and boundaries lie. Both the diencephalon and the telencephalon belong to the **social decision-making network**, a set of linked brain areas that regulate social behavior across vertebrates. One region leans toward hormonal control, and the other toward learning about places."),
]

S[38] = [
("Genes can be added to neurons in the brain of a living adult fish.",
 "In James and Bell's method, an anesthetized stickleback is held with water flowing over its gills while a needle passes through the thin skull. A needle about 0.21 mm across delivers around 300 nL of fluid at each site. The fish recovers and resumes normal behavior."),
("Injections at several depths spread a delivered gene through more tissue.",
 "One injection reaches a small region, while several stacked injections spread expression through much of one side of the forebrain. Injecting both sides brings the total volume to about 600 nL. The extent of expression grows with the number of injection sites."),
("The anterior diencephalon is the main target for aggression genes.",
 "Here the hypothalamus regulates hormones and social behavior. Reaching this region through the skull, without opening it, keeps the fish healthy. Genes delivered here act on the same circuits that control territorial aggression."),
]

S[39] = [
("A **reporter gene** makes the cells that express it visible.",
 "Fluorescent reporter proteins glow under the microscope wherever a delivered gene is turned on. In stickleback brains, a single injection produced a small glowing patch, while injections at several depths lit up much of a hemisphere. Brain tissue without the delivered gene stays dark."),
("**Viral-mediated transgenesis** uses a disabled virus to carry new genes into cells.",
 "The virus enters neurons and releases its genetic cargo, a gene plus a promoter that drives it. The cell's own machinery then reads the gene and makes its protein. The virus cannot replicate, so the cargo arrives without an ongoing infection."),
("**Histology**, the study of tissue structure, reveals which cells took up the gene.",
 "Sections through the brain place the glowing cells in their anatomical setting. The pattern of labeled cells maps where the new protein is being made. Fluorescence marks where the gene is expressed, while the cells' electrical activity is a separate property."),
]

S[40] = [
("A **promoter** is a stretch of DNA that controls when and how strongly a gene is transcribed.",
 "Different promoters turn genes on with different timing. In stickleback brains, the mCMV promoter produced expression within four to seven days. The hCMV promoter produced expression that lasted much longer."),
("With the long-lasting promoter, expression builds slowly.",
 "Fluorescence was weak at first and became strong around days 13 to 14. It persisted at two, three and four weeks after injection. A delivered gene reaches full strength about two weeks after it enters the brain."),
("Gene products need time to accumulate.",
 "Delivered DNA must be transcribed into RNA and translated into protein before it can act. Protein then builds up in the cells over days. Behavioral effects of a delivered gene appear on this slow timescale, around two weeks after injection."),
]

S[41] = [
("A **viral vector** is a virus that can enter cells but cannot replicate.",
 "James and Bell used a herpes simplex virus 1 vector stripped of its own genome. It carries a plasmid holding the chosen gene and its promoter. This vector carries large genes, has low toxicity, and works in teleost fish, where adeno-associated viruses had failed."),
("Delivering a gene in adulthood leaves brain development untouched.",
 "In **germline transgenesis**, a gene is inserted into a fertilized egg and is present throughout development. Such a gene can alter how the brain is built, and the body can compensate during growth. Breeding stable lines is also slow in sticklebacks, which produce one generation a year."),
("A gene delivered in adulthood acts on present signaling between neurons.",
 "The brain develops normally, and the new gene arrives after maturity. Any change in behavior reflects the gene's current effect on communication in the brain. Wild-caught adult males can receive a gene and keep their natural territorial behavior."),
]

S[42] = [
("A **neuropeptide** is a short protein signal released by neurons that changes how other neurons work.",
 "**Arginine vasopressin** (AVP) and its fish counterpart, vasotocin, belong to one peptide family. This family influences social behavior, including aggression, across vertebrates. James and Bell delivered a gene for human AVP into the stickleback diencephalon."),
("The delivered gene produced AVP in places where vasotocin is not normally made.",
 "Native vasotocin comes mainly from the preoptic area and ventral hypothalamus. Delivered broadly across the diencephalon, the AVP gene produced peptide in additional regions. Production of a molecule in unusual locations is called **ectopic expression**."),
("A **receptor** is a protein that detects a signaling molecule and triggers a response in the cell.",
 "Vasopressin-family peptides act through several receptor types with different distributions in the brain. Where a peptide is released decides which receptors it reaches. Ectopic AVP can reach receptors that native vasotocin release never touches."),
]

S[43] = [
("Vasotocin delivered into the brain raises the breathing rate.",
 "Fish breathe by beating the **opercula**, the gill covers, and the rate of these beats measures respiration. After an injection of **exogenous** vasotocin, supplied from outside the body, opercular beats rose within 15 minutes. The increase lasted more than two hours."),
("The effect peaked 45 to 90 minutes after the injection.",
 "During this window, breathing differed most from that of fish given saline. Breathing then drifted back toward its usual rate. A single dose of peptide changes physiology for hours."),
("Vasotocin acts on both the stress system and behavior.",
 "Breathing rate rises as part of the body's stress response, which the vasotocin system helps regulate. The same peptide family also shapes social behavior. A single injection gives a brief pulse of signal, while a delivered gene produces a lasting supply."),
]

S[44] = [
("Extra AVP in the diencephalon makes male sticklebacks more aggressive.",
 "A **charge** is a rapid lunge at an intruder, the opening move of a territorial attack. Males faced a smaller male held in a glass flask inside their territory. After the AVP gene took effect, mean charges in five minutes rose from 9.7 to 18.8."),
("Nearly every AVP-treated male increased his charging.",
 "Males given a gene for a fluorescent protein showed no matching rise. The increase appeared about two weeks after delivery, when the gene was fully expressed. Raising vasopressin-family signaling for days roughly doubled the rate of attack."),
("Charging is the voluntary start of an attack.",
 "Charging depends on the resident male's own drive, while biting depends more on how the intruder reacts. Every vasotocin-family manipulation changed charging. The vasopressin system acts on the decision to begin an attack."),
]

S[45] = [
("A single dose of vasotocin lowers charging.",
 "When vasotocin was injected into the brain and males met an intruder within hours, the highest dose reduced charging. Two weeks of AVP made by a delivered gene raised charging. Both treatments increase vasopressin-family signaling, yet they push aggression in opposite directions."),
("Timing explains the difference.",
 "Vasopressin breaks down in under a minute, so an injection produces a brief pulse. A delivered gene supplies peptide continuously, and over days the receptors and the hormonal stress axis adjust to the higher level. The same signal acts on a different system after that adjustment."),
("The effect of a peptide depends on how it is supplied.",
 "A sudden pulse and a sustained supply engage receptors in different states. Receptor types and their locations add further variation. Long-term changes in signaling reset the very system that the peptide acts on."),
]

S[46] = [
("**Monoamine oxidase** (MAO) is an enzyme that breaks down monoamine neurotransmitters.",
 "Its targets include serotonin, dopamine and norepinephrine. A **neurotransmitter** is a chemical signal passed between neurons. After release, monoamines are taken back into cells and broken down by MAO."),
("More MAO means less transmitter available for signaling.",
 "The enzyme sets how much active transmitter remains after each release. Raising its level lowers serotonin and norepinephrine signaling. Lowering its level raises them."),
("Fish and mammals carry different numbers of MAO genes.",
 "Teleost fish have one monoamine oxidase gene, while mammals have two, MAOA and MAOB. James and Bell delivered a mouse MAOA gene to the stickleback diencephalon. The fish and mammalian enzymes break down serotonin about equally well."),
]

S[47] = [
("Extra MAOA makes males more aggressive.",
 "Mean charges rose from 12.1 to 19.1 in five minutes after MAOA delivery. The size of the increase varied more between males than it did with AVP. Lowering monoamine signaling raised the rate of attack."),
("The same males breathed more slowly.",
 "Respiration fell from 40.8 to 38.1 opercular beats per 20 seconds. Males given AVP or the fluorescent protein showed no such drop. AVP and MAOA both raised aggression, while MAOA alone lowered breathing."),
("Aggression and breathing are controlled by different signals.",
 "AVP raised charging without changing resting breathing, while MAOA changed both. Acute vasotocin raised breathing, and MAOA lowered it. Each signaling system has its own pattern of effects on behavior and physiology."),
]

S[48] = [
("Serotonin restrains aggression.",
 "Low serotonin signaling goes with more aggression across many vertebrates. MAOA lowers serotonin by breaking it down faster. More charging after MAOA delivery fits this drop in serotonin."),
("Serotonin and norepinephrine also raise breathing rate.",
 "An enzyme that removes both transmitters slows breathing. Fish with extra MAOA breathed more slowly. Lower serotonin and norepinephrine account for both the slower breathing and the extra charging."),
("Monoamines link behavior to body state.",
 "The same transmitters that restrain aggression also speed breathing. Changing one enzyme shifts behavior and physiology at the same time. Serotonin and norepinephrine act widely across the brain and body, which gives a single enzyme such broad effects."),
]

S[49] = [
("Male sticklebacks differ greatly in how aggressive they are.",
 "Some males charge an intruder many times in five minutes, while others charge rarely. Charge counts overlapped widely across treatment groups because males start from very different levels. Each male brings his own baseline tendency to an encounter."),
("AVP and MAOA raised each male's charging above his own earlier level.",
 "Each male met the same intruder twice before gene delivery and twice after. Males given the fluorescent protein stayed near their starting levels. The genes shifted aggression upward from wherever each male began."),
("Aggression reflects a male's individual level and his current brain chemistry.",
 "A male's baseline tendency sets his starting point. Vasopressin and monoamine signaling then raise or lower his response from that point. Individual temperament and current signaling combine to set how fiercely a male defends his nest."),
]
S[50] = [
("A brain injection disturbs a fish only briefly.",
 "After an injection, a stickleback's breathing peaked about an hour later. It returned near its normal rate by three hours and stayed steady afterward. Normal swimming and use of the water column came back quickly."),
("Aggression tests come long after the fish has recovered.",
 "James and Bell tested territorial behavior at 14 and 16 days, when a delivered gene was fully expressed. Fish given saline showed no later rise in aggression. By the time of testing, the effects of the injection itself were long gone."),
("Recovery from surgery and the build-up of a gene run on different clocks.",
 "The body recovers from an injection within hours. A delivered gene reaches full expression over about two weeks. A behavioral change seen at two weeks reflects the gene, not the injection."),
]

S[51] = [
("A brief meeting with a rival changes gene expression across a male's brain for hours.",
 "Bukhari and colleagues let nesting males meet a smaller male held in a flask for five minutes. Control males saw an empty flask. The encounter alone drove the changes that followed."),
("The brain's molecular response unfolds over the next two hours.",
 "Brain tissue was examined at 30, 60 and 120 minutes after the intruder appeared. The telencephalon and diencephalon were read separately. **RNA sequencing** measured the amount of each RNA transcript in each region."),
("**Gene expression** is the reading of a gene into RNA, and later into protein.",
 "A neuron turns genes on and off as its activity changes. A five-minute social encounter set off waves of such changes. The brain keeps responding well after the fish and the intruder separate."),
]

S[52] = [
("A single intrusion sets off waves of gene expression.",
 "The number of genes that changed, and whether they rose or fell, differed at 30, 60 and 120 minutes. The largest overall response came at 60 minutes. The brain's molecular state kept shifting through the two hours."),
("Different genes respond at different times.",
 "Expression was mostly reduced at the early time points. By 120 minutes, many genes in the diencephalon had risen instead. Genes active at one time point were largely different from those active at another."),
("A brief encounter produces a changing response, not a single fixed one.",
 "Each wave of expression involves its own set of genes. Early and late waves serve different needs in the brain. The response rises, falls and reorganizes over the two hours after the intruder appears."),
]

S[53] = [
("Activity in a neuron raises calcium, which switches genes on in waves.",
 "During an encounter, neural activity lets calcium into neurons. Calcium activates transcription factors that are already waiting in the cell. These factors switch on a first set of genes within minutes."),
("Early genes make regulators that switch on later genes.",
 "Many of the first genes to turn on encode further regulators. Those regulators then turn still other genes on or off. Expression therefore arrives in stages, which fits the small overlap between the 30-, 60- and 120-minute sets."),
("The waves match the needs of an encounter over time.",
 "Early changes tie in with the hormonal response to a fight. Later increases, including genes for learning and immunity, support recovery and readiness for the next intruder. A wild male can face up to 76 intrusions an hour, so a new encounter may begin before the last response has finished."),
]

S[54] = [
("The two forebrain regions can respond to one encounter in opposite ways.",
 "Bukhari and colleagues read the telencephalon and diencephalon separately. At 30 and 60 minutes, the two regions changed in step. By 120 minutes, a set of genes rose in the diencephalon and fell in the telencephalon."),
("Each region handles a different part of a social encounter.",
 "The diencephalon leans toward hormonal and aggressive responses. The telencephalon leans toward learning about the place and the rival. The same event drives region-specific changes in gene expression."),
("**Regional specificity** means a molecular response depends on where in the brain it occurs.",
 "Averaging across the whole brain would blend the opposite changes and hide them. Reading each region on its own keeps the two patterns apart. A social event leaves a different molecular trace in each region it reaches."),
]

S[55] = [
("A **transcription factor** is a protein that switches other genes on or off.",
 "It binds regulatory DNA and controls how much of a gene is read into RNA. In the stickleback brain, a few transcription factors appear to steer the waves of expression after a fight. Each factor is predicted to control a group of genes that rise and fall together."),
("Named factors track the genes they are predicted to control.",
 "The factors irf8 and cebpb followed the time course of their predicted target groups: little change early, a dip at 60 minutes, and a rise at 120 minutes. A regulator and its targets move in step. Bukhari and colleagues inferred this control network from the expression data."),
("Transcription factors organize a brief encounter into a lasting program.",
 "A short burst of activity activates a few factors, and those factors set off the staged waves that follow. The brain translates five minutes of social contact into hours of gene regulation. This staged control is how one encounter can prepare a male for the next."),
]

S[56] = [
("Changing a gene shows whether it actually drives behavior.",
 "Expression studies reveal which genes shift during an encounter, which nominated hundreds of candidates in the stickleback brain. A gene can shift because a fight occurred, because of stress, or to prepare for the next fight. Raising a gene and then watching behavior shows which genes change aggression."),
("James and Bell raised AVP and MAOA and counted charges in the same males.",
 "Both genes increased charging, and each male served as his own comparison. These manipulations turn candidate genes from the expression studies into tested causes. A gene that changes behavior when raised is doing more than merely changing alongside it."),
("Expression studies and gene delivery answer different parts of one question.",
 "Expression studies say which genes respond naturally to an encounter. Gene delivery says which of those genes can change behavior. Together they move from a list of responding genes toward the genes that control aggression."),
]

S[57] = [
("A brief encounter leaves marks on **chromatin** that outlast the fight.",
 "Chromatin is DNA wound around packaging proteins that control access to the genes. Bukhari and colleagues measured a chemical mark, H3K27 acetylation, that flags active regulatory DNA. They read it in the diencephalon after an encounter."),
("The marks grow stronger over the two hours after the intruder.",
 "Changes near many genes were larger at 120 minutes than at 30 minutes. At the Pparg gene, stronger marking at 120 minutes came with more of its RNA. The mark and the gene's activity rose together."),
("Chromatin marks record an encounter after it ends.",
 "A five-minute meeting left regulatory marks that were still changing two hours later. The marks flag which genes are set up to be read. A brief social event leaves a lasting imprint on how the brain's genes are regulated."),
]

S[58] = [
("Acetylation loosens the grip of packaging proteins so genes can be read.",
 "DNA winds around histone proteins whose positively charged lysines grip the negatively charged DNA. Adding an acetyl group to a lysine cancels its charge and loosens that grip. The acetyl mark also attracts proteins that open the DNA to the machinery that reads genes."),
("Acetylation of lysine 27 on histone H3 marks active genes.",
 "This mark sits at promoters and enhancers, the DNA regions that switch genes on. At Pparg, a gene involved in lipid and glucose metabolism, more of the mark and more RNA appeared together at 120 minutes. The mark shows where genes are being switched on."),
("Some DNA regions gained the mark only after the encounter.",
 "A region that stays open can be read faster during a later encounter, a change Bukhari and colleagues call **priming**. One intrusion could thus prepare the brain's genes for the next. Lasting chromatin marks are one way a brief event shapes later behavior."),
]

S[59] = [
("A stereotyped behavior runs on top of a brain that keeps changing.",
 "A stickleback's attack and a goose's egg roll are fixed, repeatable movements. Underneath them, gene expression in the brain shifts for hours after a social encounter. Steady behavior and a changing brain coexist in the same animal."),
("The brain's late response prepares a male for what comes next.",
 "Bukhari and colleagues found genes tied to learning and memory among the later-rising ones. These support recovery, future readiness and memory of the encounter. A male grows better at detecting and repelling intruders with experience."),
("Experience tunes the internal state behind a fixed action.",
 "A fixed movement is released by sign stimuli within an internal state. That state shifts with hormones, recent encounters and lasting marks on the brain's genes. The movement stays constant while the brain that triggers it is continually retuned."),
]

TAKEAWAYS = [
("Sign stimuli release whole behaviors.", "A male stickleback attacks a red belly, courts a swollen one and leads an upright one, reacting to single features rather than the whole fish."),
("Many signals add up.", "Color, posture and internal state combine, so a rival showing more features draws a stronger response and a ready fish reacts to weaker cues."),
("Fixed movements run from a central program.", "A goose's inward egg roll keeps the same force, shape and timing once started, so it runs on even after the egg is lost."),
("Feedback steers alongside the fixed core.", "Touch from the egg guides the goose's sideways corrections, which grow with the egg's wobble and vanish when a stable object is rolled."),
("Internal state and experience retune release.", "Repeated retrieval tires one movement, incubation narrows which eggs a goose accepts, and hatching turns biting of shell edges into gentle care."),
("Brain chemistry sets the strength of behavior.", "Extra vasopressin-family signaling or monoamine oxidase makes male sticklebacks charge more, and a brief fight reshapes brain gene activity for hours."),
]

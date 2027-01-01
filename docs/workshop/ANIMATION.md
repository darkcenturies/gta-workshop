# Animation curriculum

**First watch the shot.** With the script, subtitles and audio out of sight,
describe who acts, what changes and who notices. Only then consult the
intended action. If you already know the answer, ask a fresh reviewer to
describe the movement without prompting. Label a solo review honestly.

Use this course for GTA III, Vice City and San Andreas. A new contributor
can work through the lessons with two simple articulated figures, a table,
a token and a camera. On an existing project, begin with a failed moment,
choose the matching drills and return to the whole sequence. Keep the
[review record](#review-record) with the work so another reviewer can
reproduce the result.

Work in three passes. First make the event understandable with rough poses.
Then solve movement and contact in one uninterrupted take. Finally add
the camera edits, dialogue and interface and test the transition back to
play. If a later pass hides a problem, return to the last clear version.

| If the problem is… | Start here | Bring back |
| --- | --- | --- |
| Wrong character, style or story logic | [Reference and intent](#reference-and-intent) | A comparison with one precise reason to keep or change a choice |
| Stiff, floaty or mechanical movement | [Body and timing](#body-and-timing) | A marked support interval and a comparison of two performances |
| Repetitive acting, dead pauses or confusing shots | [Acting and camera](#acting-and-camera) | A timed rough cut and an unprompted reading |
| A bad grip, handoff or seat transition | [Contact and coordination](#contact-and-coordination) | Views of both participants before, during and after contact |
| The animation is absent or different in game | [GTA playback](#gta-playback) | A trace paired with the filmed failure |
| The result passed checks but still looks wrong | [Critique and retest](#critique-and-retest) | A rejected example, a correction and a new test case |

## Reference and intent

### 1. Learn the style by comparison

Choose a short permitted example from the target build and a real action
reference. An actor can rehearse the action with an ordinary object. Record
source, rights, version, viewing angle, time range and playback speed.
Separate **observed** actions from **inferred** intent and **authored**
choices. A script supplies a reason to act. A still can support appearance
and pose. Neither establishes the timing between poses.

Freeze the preparation, main action and recovery. Trace the silhouettes,
feet, spine, head direction, hand path and negative space between people.
Compare how far the body moves, how long poses last and what the lens
allows the viewer to see. Decide what to simplify for the game's rig and
visual style. Preserve an intentional pause when the reference depends on it.

**Drill.** Reuse a set from one reference with a different cast. List the
source for the room, textures, actor, costume, head, prop, action and sound
separately. Compare the last approach, first interior view and return to
gameplay. Pass when each change has a reason and the same character can
be followed through all three views. See [character continuity](PRODUCTION.md#character-continuity).

### 2. Block the scene before polishing it

Write one sentence per change of intention. Give each actor a goal,
the evidence available to them, their decision and the visible result.
Sketch the floor plan, marks, escape routes, reach distances, doors and
camera positions. Use stepped poses to test whether the participants can
actually do what the story requires.

Build an animatic, a timed sequence of rough poses from the planned lenses.
Use a scratch read for spoken timing when available. Budget subtitle
reading time separately and test the longest supported translation.
[Simon Unger's GDC presentation](https://media.gdcvault.com/gdc2013/slides/824727Unger_Simon_FromStageTo.pdf#page=40)
shows how staging and duration can be judged before final motion.

**Drill.** A bystander hears a door, conceals a token and answers a guard.
Play it once with the guard seeing the concealment and once without.
Pass when a reviewer can identify who knows the secret and point to
the shot that gives it away. If the scene fails, change the blocking first.

## Body and timing

### 3. Establish support and weight

Mark the floor, stance foot, free foot and direction of travel. Watch the
preparation before a step, the pelvis moving over support, the swing and
the landing. Compare directions using [research on starting a step](https://pubmed.ncbi.nlm.nih.gov/32792926/).
A planned walk, a backward recoil and a stumble have different preparations.
Use the actual performance as the timing reference.

**Drill.** Walk three steps, turn toward a call and stop on a sloping curb.
Film from the side and front. Mark heel and toe contacts separately.
Through each plant, plot the contact point in coordinates fixed to the
supporting surface. During a pivot the heel can lift while the toe stays.
Preserve the planted point while fitting the pelvis, knee and ankle. Check
the frames leading into and out of the correction for a knee snap. See
[Kovar, Schreiner and Gleicher on footplants](https://graphics.cs.wisc.edu/Papers/2002/KSG02/).

Pass when the support changes read clearly, the feet follow the actual
surface, and neither the sole nor the body slides through the stop. On a
moving platform repeat the measurement relative to the deck.

**Distance drill.** For a scripted path, measure travel along the curve.
When the clip's root moves steadily forward or backward, locate that
distance between successive root keys and interpolate their times. Check
the planted foot against the ground again. In an offline GTA III PC
walk test on one rigid skeleton, the ankle moved about 6 cm along the
path during each central plant with uniform clip timing. Following root
travel reduced that to under 2 cm. Repeat on the actual rig and turns.
An ankle measurement alone cannot establish sole contact.

### 4. Control spacing, arcs and overlap

Draw the wrist position at equal time intervals. Wide gaps indicate speed.
Look for an unintended flat stretch, sudden reversal or straight line
where the elbow should carry the hand in an arc. Use key poses to state
the action, breakdown poses to define the path, then adjust the spacing.
Inspect the exported interpolation for overshoot. See [Lasseter on timing,
staging and overlap](https://graphics.cs.cmu.edu/nsp/course/15-464/Fall05/papers/lasseter.pdf).

**Drill.** Pick up the same case twice. First it is empty, then unexpectedly
heavy. Keep the case size and camera fixed. Vary preparation, acceleration,
bracing and recovery. Let the body catch up after the pull. Pass when the
viewer can tell which take surprised the actor and when the weight became
apparent. Stagger movements for a physical or dramatic reason. Applying
one delay to every joint produces another mechanical rhythm.

## Acting and camera

### 5. Direct the listener

Mark where each character learns something. Try withholding a response,
interrupting a reach, shifting support or looking for an exit. Remove an
unmotivated gesture and compare both takes. During a turn check the
relationship between gaze, head and travel direction. [Walking-turn
observations](https://pubmed.ncbi.nlm.nih.gov/11880898/) provide a useful
comparison for locomotion. Use a separate reference for a seated exchange.

**Drill.** Deliver the same short instruction twice, once as a favour and
once as a threat. Keep the words fixed. Direct the receiver's behaviour
before adding gestures to the speaker. Pass when the change in relationship
survives muted playback. A listener who stays still can pass if the hold
makes the decision legible.

### 6. Fit the face to the performance

Record which controls actually exist on the gameplay and cutscene rigs.
Time a temporary read, mark stressed sounds, breaths and closures, then
fit the broad jaw rhythm. Inspect lip contacts separately where the rig
allows it. [Carlo Loffredo's dialogue demonstration](https://www.animationmentor.com/blog/tutorial-how-to-animate-believable-lip-sync-for-dialogue-scenes/)
shows how to study the mouth against a filmed read. For a rigid head, carry
the thought through posture, head angle, pauses and shot choice.

**Drill.** Speak, pause, turn away and resume. Check three-quarter and
profile views for gaze drift, neck seams, jaw penetration and a mouth
continuing through silence. Test the final audio against the picture and
inspect the last speaking pose as control returns. Mark sound unverified
if the take is silent. Follow [sound production](PRODUCTION.md#sound-production).

**Rigid faces in GTA III PC.** Before animating a painted gaze, compare
both eyes at rest. In a Windows x64 study, the second material included
the eyebrow and cheek. Moving the pupils alone left the brows uneven.
Read the native draw groups and trace each corner, lid and brow to its
texture coordinates. Check that a lateral glance moves both pupils in the
same screen direction. Mirrored coordinates need opposite sampling offsets.
Keep a straight-ahead hold and inspect the transition through a blink.

For a reproducible check, use a permitted head with a separate eye material.
Compare the original and a mirrored eye patch at the same camera pitch.
Inspect the seam at the temple and nose in a three-quarter view. Repeat
with a silent listener and after changing speakers. For the jaw, measure
the opening on the *posed* triangles. In one offline test a wide vowel
measured about 22 mm vertically because the jaw stretched an already open
contour. Reducing the contour and hinge travel brought the same sample to
13 mm. Those measurements belong to this mesh and framing.

The study used the [mesh reader](../../tooling/source/workshop/production/character_mesh.py)
at Workshop revision `ef7a998` with Python 3.11 and compiled the two
rendering units with MSVC 14.51. Offline checks covered four mesh variants
and a silent 345-frame portrait comparison. The game renderer, audio sync
and switching live assets still need a player test. Game inputs, renders
and private runtime code stay with their owners.

**Testing blinks and turns across a cast.** In a second offline GTA III
PC check, 23 additional exposed heads had two kinds of artwork. Some
had eyes painted on the face. Others sampled a separate tile near the
edge of a larger image. Inspect the original texture dictionary as well
as the reader's output. Two native names retained capitals that the
reader had folded to lowercase. Match the dimensions too. For texture
coordinates outside the unit square, preserve the original wrapping
mode when sampling the closed lids. Check both materials on a split
face and restore them before drawing another instance.

Compare rest, blink and vowel at one fixed angle. Then draw two actors
with staggered blinks and swap the speaker. Only the active jaw should
move. Aim from the evaluated head direction toward the other head
pivot. Adding a full turn to an already rotated neck overshoots the
listener. Test a height difference, a change of listener and a pose
that already faces the target. An eight-second, 30 fps offline pair
test used the native pose calculations and a separate mesh renderer.
These checks cover the sampled geometry and timing. Live camera,
streaming and renderer behaviour still need in-game verification.

### 7. Make the edit support the action

Establish the line between the actors and their left/right relationship.
Use an establishing view to explain an axis change. Check screen direction,
eye targets, scale, headroom and the space the hand moves into. Watch the
actual delivery aspect ratio with bars, HUD and subtitles. A projection
inside the viewport can still be hidden by scenery or text.

**Drill.** Film one uninterrupted exchange, then cut it once on the
decisive action and once to a reaction. For each cut inspect the last two
samples before it and the first two after it. Compare which hand acts, the
prop's facing, direction of travel and emotional state. Pass if the viewer
can follow the important change. An off-camera gesture is acceptable when
the reaction conveys what matters. Keep the continuous take as a control.

## Contact and coordination

### 8. Transfer support between actors

Choose two grip areas that leave room for both hands. Mark the approach,
first touch, shared support, release, withdrawal and independent use of
the object. [Human handover experiments](https://pubmed.ncbi.nlm.nih.gov/33361768/)
found that sensory information and receiver movement affect coordination.
Use a visible response to the partner. No universal frame count follows
from the experiment.

For a rigid attachment, measure the prop relative to its current grip.
At transfer, evaluate both hand transforms at the same time. Express the
existing prop pose in the receiving hand's local coordinates before
changing the driving hand. Check the world position, orientation and
velocity across the switch. A large offset means the reach or grip needs
attention. Avoid hiding it with a permanent invisible spacer. Inspect the
actual mesh in profile. The [rig study](../../research/re3-sa-character-rigs-2026-10-04.md)
records an open hand that passed a centroid test.

### Field observation from a rigid handoff

A GTA III PC engine build on Windows x64 used D3D9 through DXVK on
an unswitched desktop. The initial close-up cut to a recipient whose
wrist moved 52 cm relative to the body across 44 ms. Both samples fell
after the edit. Review the first two frames of the incoming shot together.

On the next take the wrist moved smoothly, but the receiving palm
stopped about 24 cm from the prop centre. Inspecting the shoulder
showed the torso leaning away during a close gaze task. Controlling
the torso and glance separately let both participants reach. A later
take met the distance goal while a thumb obscured the marking.

The revised 1280 × 720 capture held the shot through contact. The
largest sampled change for that wrist was 5.3 cm in 42 ms. This result
belongs to one direct scene entry. The rigid fingers still relied on
wrist orientation and withdrawal to communicate release. The diagnostic
film was silent. Native presentation, other rigs and the preceding
gameplay were outside this test. Source, inputs and recordings stay
with their owner.

To repeat the comparison with the exercise below, start with an
unmodified take. Change one cue or joint group at a time. Pair the game
clock with the evaluated shoulder, wrist, palm, object and camera at each
sample. Compare both actors at the same instant, then have another
viewer describe the exchange without the dialogue or shot plan.

### Worked exercise The last token

A booth attendant offers a large brass token. A passenger hesitates,
takes it, turns it over and finds the wrong mark. The attendant notices
the passenger's reaction. Use plain figures and a disc with two distinct
faces. The following times are an authored starting point for the drill.

| Seconds | Attendant | Passenger | What the camera must show |
| --- | --- | --- | --- |
| 0.00–0.65 | Presents the near edge in an open palm | Looks down, shoulders still | Both actors and a clear route between their hands |
| 0.65–1.30 | Waits, holding the disc level | Pauses, then reaches toward the free rim | The decision to accept |
| 1.30–1.55 | Still supports the disc | Closes on the rim | Shared contact in profile |
| 1.55–2.05 | Releases, then retracts | Takes the weight and lifts | Separation without a jump or double image |
| 2.05–2.85 | Follows the passenger's face | Flips the disc and stops | The changed mark, then the passenger's response |
| 2.85–3.60 | Starts to explain | Looks back up | The attendant saw the problem |

First film this continuously. Add a close view only after the exchange
works. Try a deliberate bad version where the receiver starts late.
The check should catch the unsupported disc even if it stays centred.

For the transfer alone, mark these events on one timeline. The overlap
indicates that both hands support the same object. Only one transform
drives its motion at a time.

```text
                       touch       release
                         |            |
Attendant   =============|============|   withdraw
Passenger         reach  |============|============= lift
Disc driver   attendant  |   switch   |  passenger
```

**Worked grading example, synthetic numbers only.** At 30 samples per
second, suppose the giver lets go at sample 45 and the receiver first
touches at 48. With no other support, the disc floats for 0.10 seconds.
Grade contact **rework**. Keep the receiver's approach and delay release
until the receiving grip is secure. Recheck the next lift for a snap. If
the geometry now agrees but no one has seen the result at speed, grade
readability **untested**. Finally vary the height of one figure and move
the camera to test whether the solution generalizes.

### 9. Move the environment and several actors

**Drill.** Board two passengers, pull away over a crest, brake and let
one out. Reserve unique seats. Mark door clearance, first step, transfer
of support to the seat, driver input, passenger response and last foot
clear of the door. Start the next person when the shared space clears.
Check from outside, inside and through the glass. See [boarding and
interruptions](PRODUCTION.md#stage-a-full-vehicle).

Compare the road path, body pose, wheel centres, steering and tire contacts
separately. Sample the correct road surface under each wheel through the
crest. Record compression, extension and any intentional loss of contact.
A centreline height cannot establish four contacts. For comparison,
[Unity's wheel explanation](https://docs.unity3d.com/Manual/wheel-colliders-introduction.html)
illustrates limitations of a suspension ray over a step. Establish how the
target GTA build handles it before applying any fix.

Pass when speed, heading and steering agree through a turn, passengers
remain seated while responding to braking, and the vehicle only moves
after the intended boarding event. Interrupt the approach and repeat with
a seat already occupied.

## GTA playback

### 10. Identify the rig and audition the movement

Record game, edition, executable and asset hashes, profile, active overrides,
animation dictionary, clip, skeleton, bind pose, units, axes and clock.
Map the actual gameplay and cinematic slots. Test the unmodified action
first, then one changed track on the same actor. Preserve a list of the
bones that should stay untouched.

**Seated retarget exercise.** Keep the seat and floor fixed. Fit the same
motion to two rigs with different bind offsets. Include each rig's root
translation before measuring contact. Sample the whole take, including
the approach to each key. Track left and right soles separately against
the floor, lateral knee separation, wrist clearance above each thigh and
the crown against the roof. Inspect from the side and along the bench.
A moving head and a running clock can coexist with a pelvis turned onto
the wrong axis. Repeat in the live skin and through the reverse angle.

**Interrupted action exercise.** Log the pose owner before and after the
world update. Give an actor a sustained target, then trigger a short
action on the same arm. Check for a phase returning to zero or clamping
before the contact frame. Repeat with the target task released during
the action. For a dialogue turn, log the requested and accepted gaze
targets separately. Test a rapid reply inside the look timer and one
after it expires. Verify the camera sees the reaction before the next
line starts. Repeat after skipping and after re-entering the scene.

| Target | First comparison | Evidence to consult |
| --- | --- | --- |
| GTA III or a re3 build | Identify rigid attachments or a skinned model. Compare a native pose with the changed pose at the shoulder, wrist, neck and prop. Inspect both standing and moving. | [Rig and attachment observations](../../research/re3-sa-character-rigs-2026-10-04.md) |
| Vice City | Identify the exact edition, participant models and sequence type. Check the last filmed action, camera release and first live input separately from the mission flag. | [Japanese Vice City capture and transition evidence](../../research/vice-city-ssu-2026-11-03.md) is edition-specific. |
| San Andreas | Compare HAnim parents, node tags, palette, bind transforms and weights. Confirm the actual IFP variant before converting. Test walk, stop, sprint, turn and original fallback clips. | [Animation conversion notes](../VALKYRIE-TOOLING.md#valkyrie-animation) and the [failed gameplay conversion](../../research/dryxio-workflow.md#source-animation-conversion-abandoned-after-failed-gameplay--2026-10-05) |

**Drill.** Build a short clip card. Record what the motion actually
depicts, the usable time range, start and end poses, moving joints,
contacts, displacement, hand occupied, layers it can coexist with and
a known misuse. Watch the entry, loop and exit in the destination rig.
If the intended action is missing, author the necessary poses. A clip
name or a longer blend cannot supply a missing reach.

For retargeting, compare the evaluated source and exported transforms
in common coordinates at the beginning, inside each contact and at the
last real key. Check quaternion conventions, parent order, root ownership
and key times after conversion. For locomotion check distance per stride
against actual travel. Blend at compatible support phases. Avoid moving
the actor twice through both script translation and root motion.

### Choose tools by question

Check [the registry](../../tooling/registry.json), the
[runtime guide](../../tooling/README.md) and permitted inputs first.
Record exact tool ID, source hash, runtime, input identity, command, result
and limits for each tool used. These are routes for the exercises.

| Need | Family and source | Limitation |
| --- | --- | --- |
| Inspect root travel | [valkyrie-animation](../VALKYRIE-TOOLING.md#valkyrie-animation) · [ifp-motion.py](../../tooling/source/workshop/deploy/ifp-motion.py) | Supply an explicit existing path. Root travel misses a stationary actor's arm motion. |
| Compare rigs or seats | [Production libraries](TOOLS.md#edit-native-assets) · [animation_retarget](../../tooling/source/workshop/production/animation_retarget.py) and [vehicle_pose_fit](../../tooling/source/workshop/production/vehicle_pose_fit.py) | Check supported formats, axes, proportions and contact on the actual model. |
| Compare rates | [valkyrie-timing](../VALKYRIE-DEVELOPMENT-TOOLS.md#valkyrie-timing) · [trace comparison](../../tooling/source/workshop/tools/gta3/valkyrie_timing.py) | Compare equal elapsed intervals. Interpolation can miss a short event. |
| Validate an image sequence with PCM | [valkyrie-capture](../VALKYRIE-DEVELOPMENT-TOOLS.md#valkyrie-capture) · [capture validator](../../tooling/source/workshop/tools/gta3/valkyrie_capture.py) | Checks supplied data. It requires audio and does not film gameplay or judge acting. |

### Diagnose a failed take

**Lesson 11.** Follow one event from its intended cue to the final pixels. Pair each
captured image with a run ID, sample index and game time. Record actor
identity, expected track, all active layers, playheads, blend weights,
bone masks, root, evaluated joints, prop transform and camera. Capture
after pose evaluation for the corresponding image. [Epic's Rewind
Debugger](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-rewind-debugger-in-unreal-engine)
illustrates this inspection method in another engine.

| Symptom | Compare next | A useful controlled test |
| --- | --- | --- |
| No cue in the trace | Script branch, actor lifetime, streaming, time window and sampling gaps | Start before the trigger and log actor creation and scene entry |
| Cue issued, no matching layer | Dictionary load, ownership, active task, refusal or interruption | Compare an idle actor and one holding a prop |
| Layer exists, pose seems frozen | Source time, speed, weight, affected bones, deliberate hold | Show the clip alone, then restore competing layers individually |
| Pose moves, viewer misses it | Final camera, scale, occlusion, bars, subtitles, timing | Compare the side view and final lens at delivery size |
| Jump after a cut | Last old pose, first evaluated new pose, attachment space, blend start | Record the same action once without the edit |
| Feet drift or hands separate | Root travel, support coordinates, clip rate, prop ownership | Plot the contact error for the whole interval at two supported rates |
| Works in preview only | Loaded asset identity, fallback, model variant, update order | Compare a direct scene entry with arrival through normal play |

Count a joint once per actor and sample even if the log repeats it for
every layer. Use actual timestamps for displacement and speed. A frame gap
can mimic a teleport. An unchanged clip time can be intentional while
another layer still moves the arm. Keep findings and suspected causes
separate until a controlled change reproduces or removes the fault.

**When a running actor glides.** In a GTA III PC test on Windows x64
using D3D9 through DXVK, one actor travelled over three metres while
both feet stayed fixed relative to the body. The running clip advanced
at full weight. A crouch labelled partial still controlled the legs.
Only 30 ms separated its scheduled release from the next approach.
One long frame could skip the release. Clear the outgoing pose as the
next action starts, even if recovery was missed. A test that advanced
108 ms across the transition confirmed the crouch lost its weight.
Check the recorded stride separately for a pop or a drifting foot.

**When a take is silent.** Check the cue, the mixer and the exported
track separately. OpenAL Soft's [null backend](https://github.com/kcat/openal-soft/blob/master/alc/backends/null.cpp)
discards the mix. Where supported, [OpenAL Soft loopback](https://openal-soft.org/openal-extensions/SOFT_loopback.txt)
lets the application render the game mix into a buffer. Use the same
time origin for picture and audio. At each update, multiply
elapsed seconds by the sample rate, round once and render the difference
from the previous sample count. Listen to the exported take at a visible
impact near each end. A cue log alone cannot verify audible sync.

## Critique and retest

### 12. Judge the entire performance

1. **Read.** Show an uninterrupted take at normal speed to a reviewer who
   has not seen the intended result. Ask what changed, who noticed and
   where their attention went. Save the original answer before explaining.
2. **Inspect.** Step through anticipation, contacts, releases and edits.
   Compare old and new takes at matching events. Mark the earliest
   disagreement. Annotate the pose or draw the missing arc. [Erik
   Morgansen describes developing judgement through detailed critique](https://www.animationmentor.com/blog/ilm-animator-erik-morgansen-on-what-type-of-animator-should-i-be/).
3. **Retest.** Change one likely cause. Repeat at speed with the final
   audio, subtitles and interface. Check a second character or location
   that was left out of tuning. Preserve one rejected take and a separate
   verified comparison with the reason for the decision.
4. **Return to play.** Follow the owner's isolation rules and
   [verify the captured surface](PRODUCTION.md#capture-the-right-surface).
   Record the build and actual renderer. Test the final player through a
   normal approach, [skip](PRODUCTION.md#compare-a-skip-with-natural-completion),
   interruption, retry and first controllable action. Check camera,
   controls, inventory, occupants, audio and objectives. Label an offline
   preview, a diagnostic build and a shipping-player run distinctly.

**Final exercise.** Adapt the token scene to a seated passenger reaching
through a window. Establish the seat, sill, open glass and each hand's
reach before choosing a lens. Have the vehicle move off only after the
attendant has withdrawn. Check the same take from the street and cabin.
Pass when a fresh viewer can explain the exchange and the mistaken mark,
both views agree about contact, and play resumes with the right passenger,
vehicle and item. Record partial results if only the rehearsal is available.

### Review record

Use **pass**, **rework**, **untested** or **inapplicable** per row.
Give the evidence or reason. Do not average a broken contact or missing
story action into a passing score. Mark any requested but unverified
outcome as open. Distinguish a reviewer's recommendation from the owner's
approval.

| Question | What to keep with the verdict |
| --- | --- |
| What did the viewer understand? | Intended change, unprompted description and first unclear moment |
| Did the cast and style match? | Source decisions, matched views and deliberate departures |
| Was the acting convincing? | Preparation, weight, gaze, decision, response and recovery |
| Did contact survive motion? | Support interval, coordinate system, error and profile view |
| Did the camera reveal the action? | Shot boundaries, screen direction, occlusion and final aspect |
| Did the runtime deliver it? | Build, profile, renderer, rate, trace, sound and actual input |
| Did the correction hold? | Rejection, one change, retest, second case and remaining gaps |

Keep restricted recordings and traces with the implementation owner.
Return the reusable method, limits and negative results using the
[finding template](../../research/finding-template.md). This curriculum
describes exercises. The token exchange is a paper example, and the linked
field studies carry their own targets and verification limits.

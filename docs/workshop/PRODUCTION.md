# From reference to playback

[Run the shared production tools](TOOLS.md) for each workflow below.

Start with the exact game, executable, asset revision and target behavior.
For world surfaces and placements use the [map field guide](MAPPING.md).
Find previous observations in the [findings catalogue](../../research/gta3-public-findings.json).
Keep the previous failure and the changed assumption beside every new trial.
Rerun the affected checks when an input, winner, camera, rig or take changes.

For III and Vice City resolve the specific archive, directory and loader first.
For San Andreas check the actual archive variant, skin, animation and hierarchy.
File extensions alone do not establish interchangeability. For multiplayer add
paired client and server evidence, streamed ownership and a remote observer.
Keep licensed inputs, original voices, captured player data and private paths
out of public reports. The [method record](../../research/gta3-native-methods-2026-10-11.md)
identifies the scope of the offline examples.

## Reference alignment

Record original dimensions, pixel aspect, source date, capture timestamp,
crop origin, zoom and any edits. Mark fixed points outside the proposed
change. Separate foreground occlusion from building detail. Inspect the
original and an integer nearest-neighbour enlargement. Count repeated
elements, measure spacing, and check a second angle before filling a gap.

Fit the camera on a subset of points and measure the rest. For example, an
edge at (20, 15) and a candidate at (23, 19) differ by five pixels at the
same resolution and crop. Withheld error measures something that training
points cannot. If the camera remains ambiguous, retain both candidates.
Never stretch the source to hide a mismatch.

[Dryxio's GTA Scout](https://github.com/Dryxio/gta-scout/tree/0afb8d966a17085fa4ac059875f81402d608377b)
supports the search and Blender inspection step. Verify target support for
your reader. The [archive example](EXAMPLES.md) explains why one preview
required a disposable selection. Keep the original payload, hash, texture
dictionary, UV mapping and attribution attached to a chosen donor. Inspect
the exported result through the actual target loader separately.

### Separate design drafts from playable evidence

Keep a row for each dated script, revision, caption, screenshot and
executable. Record who appears, what the camera reveals, and what the
script actually runs. For example, an early GTA III opening describes
two unnamed accomplices and identifies the Masks as rivals. Carrying a
later character name back into that draft changes the claim. An authored
mission inspired by an outline needs its own row. Preserve disagreements
and unknowns, including model details hidden by camera angle.

For a trailer, index shots by source time and identify repeated frames
before counting independent observations. A press repost can establish a
publication bound. It cannot date the pictured build on its own. For a
title treatment, compare silhouette, letter spacing, arch and legibility
at the delivery size before choosing colour or adding motion.

## Vehicle materials

Identify the car by body, doors and model slot. Paint is weak identification.
Distinguish traffic choices, scripted recolours, fixed paint and livery art.
For each atomic record diffuse texture, mask, alpha, paint slot, vertex
colours and environment effect. Compare the same car in direct light and
shade with a locked camera. Rotate it between runs. Sample lettering, body
and adjacent transparent area separately. A bright rectangle around a decal
suggests inspecting material ownership before darkening its pixels.

Check intact and damaged variants, wheel clearance, steering, occupants,
entry and exit, opening panels, lights and distance changes. For an identical
pair, confirm the winning file, material and toggle. Measure only the car
and include an unchanged car as a control.

### Separate paint response from moving parts

For each used material slot log its atomic, paint channel, alpha, ambient,
diffuse, effect type, environment map and reflection strength. Include
nonreflective parts. A classic GTA III PC review found mixed reflective
and nonreflective slots on 50 of 52 car-class models. Averaging over the
body would assign reflections to parts that never had them.

Sweep one coefficient with fixed paint, sun, exposure and camera. Then
rotate the car and repeat in shadow. Verify which renderer consumes the
environment map before exchanging it. An alternative reflection pass may
ignore a MatFX texture entirely. Test the traffic colour table, scripted
spawn and damaged version separately. Compare registered chassis vertices
and changed panels before deciding two differently painted cars are
different designs.

For a rotating water cannon, split base yaw from barrel elevation. Attach
the moving tank to the yaw frame and the nozzle to its child. Check the
pivot, outlet and spray direction at rest, both yaw limits and combined
yaw and elevation. Inspect cab and rear clearance from above. Verify
the spray in motion even when the hierarchy looks correct on reimport.

## Character continuity

List playable, pedestrian, cutscene, head, wardrobe and portrait slots.
Map each to its actual dictionary and rig. Inspect shared UV islands before
editing painted skin. Protect approved features, attachment rings and seam
duplicates. Compare the neutral expression, speech extrema, head turns,
walking, entering a car and the first frame back in gameplay. If an actor
floats, measure terrain, collision, scripted position, animation root and
foot position independently.

For a San Andreas skin check the actual HAnim hierarchy, palette indices,
weights and bind transforms. A rigid-part attachment check from another
game does not establish a valid weighted skin. Retain the native baseline
and test a second costume through the same transition.

### Sort a donor archive before fitting

Inventory each release, author, version, rights, archive digest and internal
path. Test archive integrity before opening assets. Pair model and texture
by actual texture references as well as by name. Keep repeated names from
different versions separate. Compare the candidate with the winning
gameplay and cutscene slots in each target. In one GTA III pedestrian
survey, 30 releases yielded 69 model and texture pairs. Archive counts
give no measure of unique appearances or historical provenance.

For a wardrobe hole, reopen the exact model and dictionary used by the
menu. Supply its idle animation and compare against gameplay. In one Vice
City review a mismatched model caused a missing sleeve while missing idle
playback caused a rigid pose. Test these independently at 4:3 and 16:9.
For a replacement garment isolate overlapping original panels and inspect
the collar, shoulders and cuffs at full joint travel before removing any
hidden faces. Preserve seam weights and the approved face and hair.

## Photosculpture

Use a permitted original face, object or building. Record which details
are observed, inherited from a donor, inferred or deliberately invented.
Keep the unmodified source and an editable camera with the traced points.

1. Mark silhouette corners, feature centres and occlusions. For a face,
   include the eye line, nose base, lips, chin, ear and hairline. Keep a
   second view out of the fit.
2. Solve the camera and scale before adjusting anatomy. Write down any
   assumed depth. On a single view, moving a point along its viewing ray
   can leave its projection unchanged. Render two candidate depths from
   a side angle to expose the ambiguity.
3. Review grey volume, silhouette overlay, independent profile and turntable.
   Report residuals per landmark. Flag unseen details even when the traced
   view matches exactly. A synthetic profile illustrates a choice.
4. Transfer approved changes to the native topology. Preserve joint centres,
   seams and material ownership. Check checkerboard UVs before painted art.
   Inspect hair intersections, jaw, neck and clothing under animation.
5. Reopen the exported model with the intended reader. Compare hierarchy,
   bounds, material slots and texture names. Record whether each image is
   a reference, a study, a reimport or a native frame.

For a hybrid mesh, freeze the rig and selected UVs, then blend only the
approved region. Compare silhouettes from front and profile at the same
scale. Undo changes to a protected region by restoring its original
geometry, weights and texture ownership together. Inspect both halves of
a duplicate seam during a bend. A contact sheet of neutral poses can hide
a detached animated head or a collar cutting through the neck.

## Relating an early script to a playable location

Record the draft, page or video time and whether the evidence is a scan,
a transcription or a later account. Keep stage directions separate from
spoken lines. An instruction to hear a trial over black gives an audio cue.
It does not establish a visible courtroom. Mark any new dialogue separately.

Cross-check a named venue against the active map list, the loaded placement
file and the mission's arrival and pickup points. In a GTA III location
check, two similarly named warehouse models existed at different sites.
The vehicle stop was near the second one. A model origin can be well away
from its doorway. File names and proximity alone cannot establish the
intended draft location or prove the building can be entered. Check the
door, interior geometry, collision and mission transition before reporting
a working interior. This comparison used script and placement data only.

## Mission handoff

Inspect an existing mission with the same interaction. Log its input binding,
state, actor, vehicle, resources, camera, blip, objective, audio and cleanup.
For a vehicle objective distinguish obtaining, arming, leaving, selecting
the existing control, activating, resolving and returning control. Verify
which transitions are automatic before adding prompts or counters.

Trace normal completion, premature action, failure, missing actor or audio,
skip on both sides of a cut, retry, save/load and replay. Check for orphan
markers, lost input, repeated rewards and stale cameras. A command trace
can test branches offline. A timed native run establishes the experience.

### Check a mission list and its speakers

Count jobs by their completion events. List introductions, alternate drafts
and checkpoints separately. Two scenes can describe one job, and a single
script can run several jobs. Trace each start from a fresh save and verify
that a retry cannot advance the story twice. Check the last handoff for
an unintended return to a different storyline.

For each dialogue key, resolve the speaker, portrait, texture dictionary
and framing values in the selected profile. Check every texture referenced
by the head against that dictionary. A GTA III PC asset check found a
pedestrian model with two clumps in one archive entry. Reading the first
clump separately exposed the detailed actor's head frame. Check the frame
and material names before making that selection on another model.
Review the resulting portrait in motion, including two speakers who say
the same words. Matching caption text alone cannot identify the speaker.

Check that an in-person speaker is visible from the chosen camera after
placement. A clear view of a planned spawn point can still miss a character
moved by a collision check. Try both sides of the street with a vehicle
parked nearby. Verify the shot, hit reaction and recovery separately from
the line describing them.

In a GTA III PC camera test a clear ray to a standing speaker passed
through the shoulder of a listener. Check the actual cast as well as
world collision. Sample the lens path at the start, middle and end of
a move. Hold a clear angle if the move would enter a wall. Review the
frame with the final letterbox and subtitles visible. A tall actor can
lose the top of the head even when every ray is clear.

For passengers and drivers, use the occupied seat and the corresponding
side window. A camera based on a standing conversation can land among
the seats. Check again after the vehicle settles and when the driver
answers. On a forced exit, clear the steering animation while the
vehicle reference still identifies the driving pose.

Review the frames between locations as well. In a GTA III PC test a
pure black fade selected a loading splash during a camera transition.
A near-black fade (RGB 1, 1, 1) kept the transition plain. Start the new
shot with its actors and vehicles in place before fading in, and verify
that a skip restores control and visibility.

Check the mounted cast after archive compaction. In a GTA III PC test,
the portrait builder could read two actors from the original archive
while the smaller world built from the base script omitted both actors.
Compare the final DIR entries against every special character requested
by the new script. Check both DFF and TXD entries. When extending a
profile's own IMG, preserve existing offsets and check for duplicate
names before appending sector-aligned data.

Play through the previous delivery before checking a meeting point.
On Windows x64 with re3 and DXVK, the previous car occupied a contact's
mark and the next automated start placed the player on the roof. Leave
room to park and use a separate pedestrian meeting point. Check the
rendered scene even when the objective log shows a pass.

### Diagnose a restart during an unattended campaign

A GTA III PC re3 test on Windows x64 using Direct3D 9 through DXVK
restarted at 210 seconds of game time with no physical controller input.
This build started in demo mode. The normal pad input path cleared that
flag, but automated travel between objectives did not. With demo mode
disabled for the campaign, a repeat run passed the same point and finished
at 330 seconds.

To check another build, record the game clock, demo flag, job entry and
completion events. Compare a hands-off run longer than the attract timeout
with a run that includes ordinary controller input. Inspect the reset
condition before changing mission timers. Accelerated time can make the
reset arrive much earlier by the wall clock. Automated travel and combat
can verify progression but leave manual difficulty and navigation open.
The observation applies to one engine build. The local harness, logs and
game assets stay with their owner.

### Compare a skip with natural completion

Distinguish a movie, an engine cutscene and a scripted sequence that owns
the camera. Trace one normal run through the first actionable frame.
Record the actor and vehicle handles, occupants, objective, reward,
timers, input lock, widescreen state, camera, subtitle, audio and marker.
Compare that state with a skip immediately after entry, mid-line, during
a fade and just before release. Hold the button through the boundary and
check the next scene. Test disabled and enabled states in the same profile.
A shorter interval alone can conceal a missing handoff.

List prerequisites in order, then separate time windows, unmarked triggers
and alternate branches from mandatory steps. Observe each side of an hour
boundary, a repeat visit and a failed attempt. Distinguish an instruction
displayed on screen from spoken dialogue. A script can establish an outfit
change without the camera ever showing it. For a relocated destination,
verify the door, signage, radar icon, marker, spawn and next objective.
Inspect the retired address for stale signs.

### Stage a full vehicle

Use a per-passenger sequence of approach, stair contact, threshold, aisle,
seat, stand and exit. Reserve a unique seat per actor. Start the next
approach as soon as the threshold clears, even while the preceding actor
walks down the aisle. Keep the door open until the last exiting actor
clears it. Check the driver and every rider from both sides of the glass.
Draw the occupied interior before the transparent window during this test.

In a staged GTA III bus run, eight passengers kept distinct seats when
the interval between starts changed from 2.50 to 1.36 seconds. Record
step alignment and the last exit separately. A different bus needs its own
door, aisle and seat survey. Repeat with an occupied seat, interrupted
boarding, vehicle replacement and mission retry before generalizing.

## Animation contacts

Record skeleton revision, rest matrices, local axes, time units, root motion
and track naming. Compare first, last and intervening keys. After a crop
verify retained non-root tracks and a strictly increasing clock. Mark heel
plants, grasp, release, eye line, jaw closures and camera cuts on one
timeline. Review at speed, then frame by frame across each boundary.
Compare the same world-space hand and prop points on both sides of a cut.
Test interrupted playback and the transition back to live movement.

Public synthetic checks cover different parts of this path. From the
repository root with the documented tooling dependencies run the following.

```powershell
$tests = "tooling/source/workshop/tools/model-conversion/tests"
python -m unittest discover -s $tests -p test_animation_conversion.py
python -m unittest discover -s $tests -p test_runtime_pose_stream.py
python -m unittest discover -s $tests -p test_sa_hanim_topology.py
```

### Check continuity across a cut

Evaluate a common clock on both sides of a splice. Track the head relative
to the torso, the jaw relative to the head and the prop relative to the
hand. Measure attachment separation and change in velocity in model space.
A camera cut alone can cause an arbitrarily large screen displacement.
Keep a neutral opening frame and inspect the first few frames for a pose
carried over from the preceding clip. Review normal speed and frame steps.
A change to a shared wrist track also needs a second actor and prop.

For converted motion, compare the evaluated source and exported transforms
in the same local axes at several interior times. Check foot and hand
contacts after retiming and include the last real sample. A passing count
of bones or keyframes can hide a reversed wrist or a one-frame hold.

## Rendering controls

Record renderer revision, viewport, aspect, FOV, draw distance, timecycle,
clock, weather, gamma and active effects. Lock the camera. Toggle one pass,
then sweep morning, noon, dusk, rain and night. Measure at least ten paired
opaque locations spanning highlights, midtones, shadows and unaffected
objects for colour work. Report raw values and signed deltas. A clipped
highlight loses evidence. Check exposure before changing a texture.

Separate sky, street, buildings, props, vehicles, characters, transparent
materials and HUD. Compare gameplay, scripted camera, cutscene and return.
Check the real frame order if a treatment disappears at a transition.
Keep a timing sample and repeat high-motion sequences for performance work.

### Isolate a lighting or HUD fault

| Symptom | Controlled comparison | Inspect next |
| --- | --- | --- |
| Pavement turns blue | Old hour with old filter, new hour with old filter, new hour with revised filter | Timecycle interpolation and filter order. Retest noon, sunset and midnight. |
| Clouds have a grey rim | Compare alpha edges over both a bright sky and a dark sky with grading held fixed | Transparent border colours, blending and depth placement |
| Entire shaded street looks dirty | Toggle direct sunlight separately from ambient and contact shadow | Attenuate the direct contribution first. Look for lost road markings and double-darkened walls. |
| Character occlusion seems absent | Compare off, installed and exaggerated strengths at the neck, clothing folds and a windscreen pillar | Inspect depth coverage before increasing strength globally |
| Motion smear remains at zero | Freeze the camera, pan, then stop with history blending and the dedicated blur switched independently | Log the strength actually received by each pass and the first frame after a cut |
| Lamps trail a car | Follow a moving source through braking, fade and removal | Keep updating its position while it exists. Check for an orphaned light after removal. |
| A whole tower glows | Compare unlit glass, masked rooms and opaque framing in a matched night view | Verify the actual UV mask and stable room selection across frames and distance changes |

For a HUD comparison keep the unscaled frame and inspect a nearest-neighbour
enlargement. Sample opaque glyph interiors separately from the top and bottom
of the gradient, outlines and offset shadow. Check narrow digits, large
money values, punctuation and adjacent atlas cells. A coloured line along
a black shadow can come from filtering a neighbouring icon. Test padded
edges and the sampler footprint before changing the shadow colour.

Toggle cash digits, general lettering, icon colour, help, subtitles and
result headings independently. Check the feature off as well as on. For
a redirected help message substitute remapped keys, preserve the complete
text and let an arriving regular message take priority. Suppressing a
radio label must leave station selection and audio intact. Verify vehicle,
district and radio overlays separately during capture.

## Visual comparisons

| Question | View | Common misleading result |
| --- | --- | --- |
| Does it fit? | Matched still, plan and section | A silhouette hides depth |
| Does it tile? | UV checker and native-size crop | A scaled preview hides seams |
| Which surface changed? | Flat material IDs and shaded pair | Background movement dominates the difference |
| Does it move correctly? | Time-aligned clips with contacts marked | Matching endpoints hide sliding |
| Does the UI survive? | Original-resolution frame and enlarged glyph edges | Resampling hides bleed and clipped borders |
| Does audio line up? | Audible A/B with timecodes and cues | A waveform can hide the wrong word |

Always include the untouched source beside annotations. Label conditions,
assumptions, version and capture method. Compare before, candidate and
reference at the same scale. State what the view cannot resolve.

### Capture the right surface

Match the capture source to the game window after launch. A bootstrap
window may disappear before gameplay. Verify a changing frame, the
intended edition and a known landmark. Compare game capture with a still
from the same scene. Test switching focus, pause and return. A clean
photo mode frame can differ from a frame with only transient labels hidden.
For sound confirm the recording includes the target output and compare
one visible cue with its audible onset. A silent track in a valid container
does not show that the engine was silent.

For re3, choose a [tested capture path](../../research/re3-d3d9-offscreen-capture-2026-12-24.md)
before launch. Native Direct3D 9 worked with a never-shown window and
camera readback on the default desktop. For an existing windowed player,
the off-screen PrintWindow method requires permission to use that desktop.
On a separate desktop without switching, native adapter initialization
failed while DXVK produced gameplay frames through Vulkan. Confirm the
actual renderer, fresh output and exit status separately.

### Review a changing set of shots

Keep a stable view ID, source identity, target version, camera, crop,
mask, load delay and selected resource hashes. Save an annotation in
original pixel coordinates, including its frame, bounds and question.
Link each decision to those inputs. Show the previous accepted image,
candidate, reference and optional difference layer. Keep display-only
brightening out of the measured images. Reopen dependent views when an
input changes. A different note or alternate angle on the same street
need not invalidate an unrelated approval.

Count archive records, distinct exposures, candidate views and decisions
separately. For example, 85 open records with two duplicate pairs give
83 views. If 26 have comparisons and one has a disputed date, keep the 56
missing matches visible. Group repeated photographs without discarding
their source IDs. Separate an uncertain date from an uncertain location.

Show one full reference and one full candidate per decision. Label an
offline model study, an older capture and a staged event separately from
the current game. A helicopter placed for a light test says little about
ordinary traffic. A bumper seen after a forced impact says little about
the intact model. Keep a control for each. A drawing without a vote is
still a note. Export and reload the review to check that old marks remain
on their own images when a camera is replaced.

If a cropped detail comes back, locate it in the original capture before
placing a world marker. Verify the inner pixels without borders, then add
the crop offset. For a horizontally flipped preview of width `W`, a
zero-based pixel centre at `x` maps to `W − 1 − x`. Undo display scaling
and reflection in reverse order. A click at column 20 on a mirrored
640-pixel image therefore selects column 619 in the source. Keep the
world coordinates unchanged. See [Bedford Point](MAPPING.md#bedford-point).

For a moving sequence, retain a shot list keyed by source frames and
output presentation timestamps. Mark a point without pausing, a loop
with in/out times, or a box on a decoded frame. Convert preview positions
through the displayed video rectangle, excluding letterboxing. On a
recut, remap through source identity and recheck both sides of each edit.
Retire notes on deleted shots. Distinguish rendered inserts, gameplay
captures and reconstructed titles. Check the final encode for repeated
shots, missing HUD layers, truncated sound tails and a stale closing card.

## Sound production

Check existing banks, dialogue keys, transcript, trigger, locale, usage rights
and scene first. Keep recovered recordings distinct from synthetic takes,
new effects, edits and placeholders. For authorized generation record the
model revision, direction, settings, seed and approved reference identity.
Audition a clean performance before processing. A seed alone is insufficient
evidence of speaker consistency. Compare a continuous scene with pickups
in context. Save the dry take and exact processing chain.

For effects separate attack, body, tail and loop points. Compare isolated
playback with rapid retriggers, overlapping sources, near and far positions
and interruption. For radio check transitions, ducking and resume. Decode
the final encoded asset and check sample rate, channels, duration, level,
silent channels, loop joins and full-scale samples. Listen to the result.
Bind cue times to the exact final take. Realign after any timing change.
Check subtitles, pause, skip, retry and the next scene for leaked sound.

### Change typing pitch while keeping the letters in time

When a caption uses a typewriter click per letter, changing the playback
rate of a whole word also changes the spacing between clicks. Resample
each strike separately at the speaker's rate. Start each one at its
original sample position and leave room for the slowest strike to finish.
Check the mixed peaks where strikes overlap.

An offline C++17 mixer check used a synthetic 3,600-sample mono strike at
48 kHz. To reproduce it, set samples 0 and 240 to 16,000 and 8,000 and
leave the rest zero. Mix three copies with linear interpolation at each
rate below. The first peaks stayed at samples 0, 960 and 1,920 in all
three runs. Measure the second peak relative to each first peak.

| Playback rate | Second peak offset in samples | Total buffer in samples |
| --- | ---: | ---: |
| 0.75× | 320 | 6,720 |
| 1.00× | 240 | 5,520 |
| 1.25× | 192 | 4,800 |

These measurements cover spacing and allocation. In the game, listen for
a clipped tail when the next word starts. Check the default rate for an
unknown speaker and confirm that skipping a scene stops the last click.
The synthetic example requires no game recordings or private assets.

### Show both occupants leaving a parked vehicle

Start with the driver and passenger in their seats. Frame the front of the
vehicle with space for both open doors and hold the shot through both exits.
In an isolated GTA III test, a stagger of roughly four tenths of a second
made both exits readable. Verify the doors from the final parked position.
Nearby traffic can pass through the far side of the shot.

Wait until the actor is out and can accept commands before assigning the
next action. A walking objective left active during a close-up carried the
actor out of frame in a recorded test. Clear that objective, turn the actor
to face the target and follow the live position during the close-up. Check
the reverse angle at the exact action frame. A foreground bystander can
obscure a reaction even when both camera endpoints have clear sight lines.
If a cut hides a prop transfer, check that the recipient reaches the prop
before cutting back. Review the final take at normal speed as well.

### Test captions during a blackout and actors inside moving vehicles

In an isolated GTA III test, fading the entire picture to black also hid
the dialogue overlay. The sound log still contained the cues. A dark
surface facing a fixed camera kept the text readable while the game
rendered the rest of the scene behind it. Check the first and last frames
of each line and remove the surface on completion, interruption and skip.

A fixed camera can reset player visibility each frame. Check for a second
appearance in the background when a scene uses a seated double. Keep the
original character inside the vehicle shell with gravity and collision
suspended for the shot. Restore both when the character returns to play.
Inspect the entire approach on sloped roads. A camera with constant
world height passed through a following vehicle in one take. Sampling
deck height along the route kept the camera above the escort.

A successful automated visit to a room can miss a blocked passage if the
test moves directly between objectives. Check the mounted floor with
vertical probes and test both sides of the route at ankle, torso and head
height. Record the time from the end of dialogue until the exit activates.
An exit radius that overlaps the arrival position can end the visit
before the player takes a step. Walking the route with normal controls
also tests turns, camera clearance and collisions with other characters.

### Verify a rooftop conversation and a distant effect

A vertical floor probe can succeed in a shallow pool. Compare the rendered
water and paving triangles with the collision height at each foot position.
Check the full landing area of a fall, both actors in a reverse angle and
the camera path. For a garage below a road, check elevation separately from
the arrival radius. Try stopping directly above the marker first.

A weapon event can select its sample from the emitter's current weapon.
Check the emitter, listener position and audible range before changing the
volume. For a distant scripted report, trigger one effects cue when the
action crosses the impact time. Use a separate source so a typing sound
cannot stop the report. Test a frame that skips over the trigger time, a
second frame after it, a muted effects setting and a skipped conversation.
Distinguish a capture of the submitted sample from a recording of the
listener's final mix. A playing source can still have zero gain.

### Replace one sound without changing its neighbours

Compare a bank index and decoded payloads before and after the edit.
Identify the trigger, loop, sample format, gain and other users of the
same slot. Check the changed entry and hash the unaffected payloads
individually. Offsets can move after a length change. One GTA III pager
test replaced a single alert with two short 3.2 kHz tones and retained
3,031 other sounds. Separate OpenAL audition from evidence of the game
trigger. Test a rapid second message and a higher-priority interruption.

For a spoken pickup keep the scene, camera and surrounding mix constant.
Audition the previous take followed by each candidate with a lead-in and
the next line. Mark the breath, mouth opening, stressed vowel and closure.
A laugh and a spoken line can sound like different performers. Check both
before approving a voice. Keep a cue list per encoded take. For impact
variations compare the onset and tail at matched level, then listen to
successive collisions and check for samples shared with other events.

For a score edit retain the clean source identity, permitted stems and cue
sheet. Mark action beats, the first music entry and the end-card accent.
Check the lead-in to each cut and replay the final fade after encoding.
A visual hit on the beat can still mask a line of dialogue.

## Review record

Record question, version, rights, prior finding, evidence type, input hashes,
tool revisions, changed variable, unaffected control, reproduction, observed
result, failed alternatives, remaining uncertainty and rollback. Report
source checks, export, reimport, installation, actual playback and
distribution separately. Return the reusable result and limits to the
[catalogue](CATALOG.md) without the restricted inputs.

### Verify selection and rollback

Reconcile selected, optional and excluded entries before building a
profile. Read a shared dependency once for a paired comparison, then
evaluate each target's selection independently. Reject a changed identity,
unexpected dependency or short read. For archive overlays compare the
winning entry, each merged collision record and both profile caches.
A warm cache can hide an invalid rebuild. Repeat cold and after one
controlled input change.

Check file identity before updating hardlinked entries. Replacing one
directory entry can leave another profile using the previous data.
Inspect mutable paths, locks, save location and rollback separately from
immutable assets. Test interrupted startup and a relaunch with the same
profile. A trainer switch checked before the profile loaded once read
the default even when the menu showed it enabled. Verify module loading,
the shortcut and the gameplay action independently. When switching to a
single launcher, check the normal shortcut with the feature both ways
before retiring a secondary entry point.

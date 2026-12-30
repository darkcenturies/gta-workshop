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

Start with the [animation curriculum](ANIMATION.md) for staging, acting,
physical contact and review. Use the [worked exchange](ANIMATION.md#worked-exercise-the-last-token)
to practice diagnosing an edit that hides a broken transfer.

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

#### Measure the gap between a mission title and its instruction

In a 1280 × 720 GTA III re3 capture (Windows x64, D3D9 through DXVK
3.1.1), a right-aligned title and a centred objective shared columns
898–1001. The last row of gold title ink was 586 and the first row of
yellow objective ink was 594. That leaves seven intervening rows before
accounting for shadows. The coloured letters cleared each other in this
frame. A second line, a long destination or an earlier point in the fade
could change the result.

To repeat the check on a permitted frame, isolate each text region at
native size. In this example a Pillow RGB scan kept pixels with red above
168, green above 140 and blue below 65. Inspect the mask against the
scene, especially near lamps. Intersect the horizontal spans before
subtracting the last occupied row above from the first below, then
subtract one. Repeat with outlines, remapped controls and wrapped text.
If the space is tight, try moving the title while keeping the instruction
in a stable position. Compare on the same frame and check the transition
in motion separately. The private frame and build are withheld. This
measurement covers one still, with no new player run.

#### Compare a counter layout with its source

Keep the recorded corner separate from the proposed one. In an offline
GTA III re3 comparison, two captures used the same 16:9 aspect ratio but
different heights. A 400 × 220 corner at 720p corresponds to 800 × 440
at 1440p. Comparing a fixed number of pixels would have cut off part
of the larger example. Keep the originals for checking individual texels.

Render the target digits from their actual sprite cells or draw routines.
Use one clock, cash value and weapon state for both candidates. Check what
the ammunition field counts before comparing numbers. In this example,
50 in reserve plus 30 loaded appeared as 50-30 in one layout and 80 in
the other. Both represented the same ammunition. Check empty slots too.
Two equipment states on three scene backgrounds exposed where bright
signs showed through transparent weapon tiles. These were browser previews
using local artwork and an offline C++ counter sample. They establish
neither native blending nor gameplay behaviour. The assets and private
implementation stay with their owner.

For a full-frame comparison, save an ordinary gameplay frame before
entering photo mode. In a Windows x64 re3 check at 1280 × 720 (D3D9
through DXVK 3.1.1), hiding the photo interface gave a clear view of
the same street. The camera framing changed, and a mission marker visible
on foot disappeared. Use one clean frame for every candidate in a given
state. Keep the original as a separate reference and label simulated
values. Do not treat the two camera views as a registered pair.

Check the ammunition separator at display size. In a follow-up offline
preview at 720p, a small atlas dash disappeared between two clear pairs
of digits. Reducing the weapon alone would not ensure the punctuation
survived. Giving the dash an explicit horizontal stroke in its own cell
made it visible in all four armed previews. Compare the armed corner
with the empty slot and check the whole frame again. The same two
unobstructed scene regions matched the source pixels in all twelve
previews. This checks the comparison layout, not the native font sampler.

For a transparent weapon tile, compare the proposed frame with two
controls. Outside the tile, pixels should match the previous HUD. Inside
the clear parts of the tile they should match the clean scene. A second
720p test rendered a separate double-resolution RGBA layer for four
designs in three states. Testing only the corresponding 2 × 2 alpha
samples gave a few one-pixel discrepancies at filtered edges. Requiring
a clear one-output-pixel margin around those samples gave exact RGB
matches in all twelve interiors. Inspect edges separately at integer
magnification. A transparent centre alone cannot rule out a dark fringe.

For a palette comparison, check whether the source icon already carries
its final colours. At native size and full opacity, sample opaque fill
against the original sprite and clear pixels against the scene. Exclude
the ammo text from both tests. Across five palettes in three states,
both samples matched exactly in all fifteen offline frames. Pixels outside
the counter, meter and wanted regions also stayed identical across the
five palettes within each state. Check the outlines
visually as well. A flat tint applied to the alpha mask can erase dark
outlines while preserving the silhouette.

To check a wanted row, render two and six active stars on the same
frame. In one 720p offline test, a bright sign showed through the gaps
around an inactive star. Its 25 × 25 sample contained 158 bright pixels,
close to the 170 around an active star over a dark wall. The test counted
pixels with mean RGB above 145 on an 8-bit scale. That count alone could
misidentify the state. Compare the same slot across both renders or
sample only the interior of its mask. Keep a second case with a mixed
eight-digit cash value to expose spacing problems hidden by repeated
zeros. Inspect both at the intended display size.

When coloured radar tiles look grey in play, inspect the shader around
the final tile draw. In a Windows x64 re3 test the correct region grid
was already streaming. A shared monochrome pass still converted its
colours. Drawing those tiles in colour retained the grid and the normal
blip pass. Test at a junction with a distinct road and railway, then
turn the player and verify the compass and player arrow independently.

To confirm one repeated accent colour, capture a fully visible district
name at the same instant as the clock and radar. In a 1280 × 720 DXVK
3.1.1 gameplay capture on an unswitched desktop, the same exact RGB
triplet occurred in all three regions. Sample solid interiors. Edge
filtering and district fades produce intermediate colours. A separate
scripted test on the same player exercised partial armour, a rifle clip
and two and six active stars without changing the shipped scripts.

To restore a previous radar style on a newer city, retain the current
street geometry and compare archive entries by name, offset and size.
In one follow-up build all 49 changed entries were radar tiles. The
archive directory, collision, routes and scripts matched the live
installation. Restoring the tile colours also required restoring the
original draw pass, border and rotating symbols. Check the actual map
interior separately from mission and service markers, which can remain
coloured over a monochrome map. Run the overlay twice on an already
configured build and compare bytes. A new wrapper can contain the entire
old draw call, so finding the old call alone does not prove a rollback.

Check the settings file after closing the player even if no preferences
were edited. In this check the pause route rewrote the radio selection
and two sensitivity values. Preserve a comparison of the active settings
in memory for the session, verify any restoration against that input and
check the live cache separately. A clean process exit alone missed this.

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

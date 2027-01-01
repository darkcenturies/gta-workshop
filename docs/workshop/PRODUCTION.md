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
zero-based pixel centre at `x` maps to `W Р В Р’В Р В РІР‚В Р В Р вЂ Р Р†Р вЂљРЎв„ўР вЂ™Р’В¬Р В Р вЂ Р В РІР‚С™Р Р†РІР‚С›РЎС› 1 Р В Р’В Р В РІР‚В Р В Р вЂ Р Р†Р вЂљРЎв„ўР вЂ™Р’В¬Р В Р вЂ Р В РІР‚С™Р Р†РІР‚С›РЎС› x`. Undo display scaling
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

### Diagnose a rejected original game folder

Record which program asked for a folder. An updater needs a verified mod
installation or an empty destination for a fresh install. A first-launch
importer needs the directory above the original game's data and models.
An empty directory inside the original game can pass an emptiness test
and still fail the importer's separation rule. Check the destination
before downloading and again before moving files into place.

For the [Windows x64 1.1 release](https://github.com/darkcenturies/race-n-chase/releases/tag/open-beta-win64-1.1),
the ZIP's `engine/recipes.gz` listed 19 original inputs. On a
case-insensitive Windows volume, two spellings of `data/particle.cfg`
identified the same file with the same required digest. All 19 checks
matched one classic PC installation. Count distinct files separately
from checks and keep every required digest comparison. One matching
installation cannot establish compatibility with every edition.

When a player reports a blank interval, ask which window they last saw.
In [the 1.1 updater](https://github.com/darkcenturies/race-n-chase/blob/51cc9297df2315000ca3689764db2cd41a9ecb6e/updater/Program.cs),
**Open game folder** opens Explorer. The player starts the game separately.
The [first launch](https://github.com/darkcenturies/race-n-chase/blob/51cc9297df2315000ca3689764db2cd41a9ecb6e/mods/open_beta/FirstLaunch.cs#L545-L578)
checks the selected source before showing the game window and its progress
bar. Record folder confirmation, first visible progress and arrival at the
menu or mission separately. This source review establishes the order only.

For earlier feedback, resolve the profile and check the renderer first.
Show the game window before validating the selected folder. Keep the
folder dialog and repaint loop on the window thread while a worker reads
the archives. Count completed files, then advance to the next step only
after verifying the rebuilt content. Test a rejected choice, a retry, a
returning player and cancellation before releasing the installation lock.
Keep preparation without a window separate from hidden verification.

Check the exported progress image with a viewer that respects transparency.
In an offscreen Windows capture, GDI drew the icon, progress bar and label
correctly, but left the high byte of many pixels at zero. An RGBA export
hid the entire bar and label. Export the captured frame as RGB or mark
every pixel opaque after drawing on the solid background. Keep the source
icon's transparency intact.

On an unswitched Windows desktop, a window DC copied with BitBlt returned
pixels from the active desktop even after the game window's process and
desktop were verified. Avoid screen copies. For the GDI startup screen,
use PrintWindow with the verified game window and a private memory DC.
For rendered gameplay, use the player's own frame capture. Check the first
frame before collecting a sequence.

When renaming a Windows player, test the old updater's handoff first.
Verify one recognized player per inventory. Check for an unrelated file
at the new destination and test an interruption after moving the old
player. Verify both portable shortcuts and copies that Windows resolved
to absolute paths. Check the target, launch arguments and icon index
independently. For [CLEO Redux 1.6.0](https://github.com/cleolibrary/CLEO-Redux/blob/1.6.0/docs/en/embedding.md#manifest),
the host manifest can retain the original game identity across a rename.
Check the script log after launch as a separate test.

For a Windows GTA III mod update, check the selected files as well as
the ZIP. In a map comparison, the same ten building models shipped in
both versions. The game used four models from the intended building
pack, four from a district pack and two from a lighting pack. Compare
the active hard links or file hashes against every provider. Check
individual collision records and textures in merged files separately.
In an isolated profile, raising the building pack above both competing
packs selected all ten models, four collision records and four textures.
Use matching near and distant cameras to confirm the result. A fresh
profile can differ from an upgrade that retained its old priorities.
Test a missing priority and explicit user choices, including zero.

Count the controls the player actually sees. In a GTA III Windows x64
test under DXVK 3.1.1, the archive had 56 top-level mod folders. Three
fresh launches produced 54 switches in each of two linked profiles and
110 in a clean profile. Compare the generated catalogues by switch ID,
label and enabled state. One existing installation added three loose
folders and retained every bundled setting. Count one row per switch
and exclude the separate records for priorities and dependencies.

Keep category navigation independent of priority editing. If three
components use priorities 100, 99 and 85, writing the displayed group
default to every component changes which of them wins. Test a mixed
selection through an off/on cycle, a restart and an upgrade. Check the
selected file hashes after each step.

Compare menu labels separately from IDs and folder names. In the
Windows x64 test above, the 54-entry and 110-entry catalogues shared
40 IDs. One ID had different labels across profiles, and one label
belonged to two IDs. Joining by label would lose a setting. Check
the files each entry supplies before grouping it. One generated
vehicle ID supplied models and textures for two gang members.
Keep existing IDs when changing display names and verify that each
profile retains its selections.

When retiring a loose add-on, close the player and compare file hashes
before removing anything. Two different GTA III mission scripts in a
Windows x64 installation were both 1,332 bytes. Only one belonged to
the add-on. Check the original folder, the loader's mirror and the
selected script in each profile. Remove verified add-on files before
clearing their receipt entries. Compare each remaining setting and
script with its previous value. This offline check cannot establish
mission playback.

A separate mod folder can also contain a fix already shipped inside a
district. In one comparison both the model and its individual collision
record matched the release. Another model differed, but applying the
committed authoring operation to the released mesh reproduced the loose
file byte for byte. Verify the generated output against the archive
before deciding whether the fix still needs to ship.

Exercise grouped menus with the original catalogue order intact. Keep
the full index for settings consumers and pass only the filtered count
to the search function. Move Back after the last visible row each time
the group changes. In a Windows x64 navigation harness, two 54-switch
catalogues each exposed eight groups and two independent entries. A
fixture with 30 added folders put those choices in one scrollable list.
Test a long list followed by a short one, then an independent entry
and a return to the same selection. Check a clean profile separately.
The harness used recorded catalogues and simulated frontend callbacks.
It did not test controller input or in-game drawing.

When checking a changed map, compare pickup positions and stunt triggers
with the original script. Then check the placed collision and visible
meshes separately. A shop floor can disappear while the pickup remains
at its old height. Sample standing room throughout the pickup radius
and check moving bridges at both limits. For jumps, sample the approach,
takeoff and landing across the width of the route. Compare the ramp lip
with the bottom of the trigger. In one offline comparison all 100 pickup
positions and 20 jump definitions matched, yet two pickups lacked nearby
support and one ramp had become flat road. Confirm access in play by
checking the counters after each pickup or landing.

Check a relocation against a previous save. On classic PC III, existing
pickups carry their own coordinates. Moving the creation point alone
misses those records. In a read-only test of 100 saved packages, vary
the collected state of three affected entries across all eight combinations.
Run the update twice and compare every record. Only active targets should
move, once each. Keep the jump ID and award logic intact when moving a
stunt. Check the zone gate, takeoff, airborne checkpoint and camera sight
line together. Follow up with a drive and a save reload in play.

Reload the same earlier save for each independent trial. Capture the
approach and the HUD confirmation, then compare the counter before and
after. On Windows x64 with DXVK, three pickup trials and two stunt trials
each advanced the relevant counter once. Automated positioning and a
controlled approach speed test registration. Check street access and
landing quality separately. Record failed approaches too, since an
airborne car can miss the checkpoint.

Trace each suspected engine constant through the staging manifest, compiler
inputs and actual plugin target. A duplicate include can be unused while a
second copy is the live mod. Check every consumer of shared arrays before
changing them to runtime lists. Resize any parallel renderer caches from the
validated list, then exercise zero entries, one entry and the full set.
Verify a higher-priority custom mesh separately from a stock model with the
same name.

Follow each default through first launch, settings recovery and live reload.
Check the launcher's staged files against the paths the runtime actually opens.
For radio, trace the duration probe separately from playback and dial artwork.
The pack selects the recording and artwork. The player validates stream slots
and preserves station numbers in saves. For live changes, let data select a
known operation and keep its writable destinations bounded in code.

For a grouped menu, separate display order from membership. Use the same
variant pairs when the menu unchecks an alternative and when the launcher
writes the selection. Preserve the selected subset when a group is paused.
Include a mixed selection and a custom override in the review. For outfits
and weapons, distinguish saved keys and slot numbers from display names,
model paths and animation choices. Keep the former stable across renames.

Trace each profile through its build scripts, patch overlays and generators.
Use one reviewed framework revision across those paths. Retire superseded
exporters and generated copies when the last caller moves. Keep format and
save compatibility checks independent of content defaults.

Keep native permissions in the host's trusted catalog. Match a package's
declared operation, provider, scope and supported engine before mounting it.
Generate shortcut targets from the same registration data. A loose add-on
must never be able to grant itself a native permission.

For setup screens shown before profile selection, read the installed
presentation table directly from the trusted application directory.
Keep the progress step numbers in the callback contract and store the
labels and font choice in the table. A missing label should leave setup
usable. Direct launches need an explicit data location too. Keep their
defaults separate so a managed launch with no selected components cannot
accidentally enable the standalone pack.

A profile can choose a supported layout without defining what counts as a
trusted original. Keep sizes used for discovery separate from independent
validation of file contents. When a script switch is queued, apply gameplay
rules to the running script until the new virtual machine is active.

For content that changes independently of a player, run the same binary
with two different mod files. Include an absent file and a disabled provider.
Launch a second profile with the first profile's environment inherited and
check that no stale file is selected. Compare the updater's requested byte
ranges against the data changes and verify the installed executable stayed
identical. A native reader test alone cannot verify the launcher or updater.

For saved pickups, let one rule list every previously shipped destination.
Reject ambiguous positions before applying any rows. Use a fresh verified
script for each change of stunt routes. Keep byte offsets in the game format
adapter and accept only typed positions and dimensions from the map.

Test a missing file, a changed file, a read lock and a linked folder
separately. Report the relative filename and the cause. Then lock the
verification record while leaving the originals intact. A failure to
read that record should point to the cache, without repeatedly asking
the player to select a different copy of the game. Exercise cancellation
and verify that a failed choice never replaces the saved location.

### Check compatibility with a different source file

[FulGer's Beta III 0.3.0 installer](https://github.com/FulGerNet/III-beta/blob/v0.3.0/docs/installer.md)
checks the rebuilt resource even when the input file differs. An exact
source digest can save a trial rebuild. For other inputs, verify the
expected size and SHA-256 of every dependent output before promotion.
Bind cached results to the recipe, active source and archive mapping.
An output match proves nothing about unrelated source bytes.

An absolute IMG offset can point into an unrelated model after repacking.
At package creation, resolve the source span against the original DIR.
Record the **source member** and the offset within it. A texture can come
from a dictionary with a different name from the target. At installation,
check the selected index against its archive, resolve each name and
require the entire read to fit the member. Cover loose model restorations
as well as the main patch list. Test a mismatched archive and index even
after a successful run with the same output cache.

In a [Windows x64 setup check](https://github.com/darkcenturies/race-n-chase/commit/cf9b074449e97189b2fa6030c41c6bbcd2bb0e4e),
2,107 recipe reads mapped to 171 named members. Another 45 loose reads
mapped to 44 members. A controlled fixture shifted all sectors, reversed
the index records, substituted a larger compatible menu dictionary and
appended padding to the other inputs. All 18 original files differed.
The 144 tested outputs matched on initial preparation, warm reuse and
switching back to the baseline. Separate negative tests rejected altered
required bytes and a stale index. This offline check excluded radio
decoding and gameplay and covered one retail edition.

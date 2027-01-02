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

### Compare script startup across formats

For PC III, Vice City, San Andreas and converted Liberty City Stories
data, separate the file offset from the address inside the main script.
Follow the forward jumps over headers, check each target against the main
segment and record the first ordinary instruction. Inspect both the command
and how its arguments are encoded. A shared command name can have a new
number, or a label can acquire a type byte. Checking names alone misses both.

An offline comparison of locally supplied files found the script name
at command 0x03A4 in the three PC formats and 0x03A9 in the converted
Stories sample. A fixed eight-byte label worked on the III and Vice City
samples. San Andreas required the type byte before the label. These
observations are specific to those inputs. Other editions need their own
checks. Retail patch levels were not established.

Test with a truncated label, an invalid jump, a loop and a nested call.
Keep a bound on steps and stack depth. Record the first command that
cannot be interpreted. For a mission launch, verify the requested index,
mission byte range and return to the caller. A working directory lookup
or a camera at the decoded start position establishes neither objective
progress nor control handoff. Verify both during gameplay. The input
files, private traces and implementation are withheld.

For an opening that asks the character to use a vehicle, capture the
objective before input and after taking the driver seat. Check that control
was enabled, the active character became the driver, movement changed the
world position and the script advanced. A vehicle seen during a cutscene
is insufficient. Record mission completion and save reload separately.

Check the audio runtime even during silent graphics tests. A library can
load successfully and still lack a required extension. In one local test
the startup failure was resolved by providing OpenAL Soft with callback
buffer support. A null device can exercise initialization, but it does not
verify sound quality or timing.

### Verify a common simulation step

In a Windows x64 check with III, Vice City, San Andreas and converted
Liberty City Stories inputs, a single output file alone could not establish
shared execution. Count external references from each set of compiled
objects and require exactly one linked definition of each shared operation.
Then trace repeated calls from inside those operations during a controllable
objective. Record the executable hash and selected data for every run.
Link evidence alone cannot tell whether an opening reached a particular path.

Exercise a thread that removes itself and one that deactivates the following
thread. Read the next pointer before dispatch. Include an immediate wake,
a future deadline and deadlines straddling a 32-bit millisecond rollover.
The half-range comparison assumes waits below half the counter range.
For camera planes include a sphere tangent to each plane. For mixed compiler
builds compare actual motion results across the calling boundary. These tests
do not establish equivalent AI, save behavior or performance. Local source,
inputs and gameplay captures remain with their owners.

### Verify a common Vulkan command path

Two renderers can use Vulkan and still build every scene independently.
Check each graphics library's external references as well as the game
objects. Trace drawing, queue submission and presentation separately.
A host can submit frames repeatedly between simulation updates. Compare
simulation time with wall time and report submitted frames separately.

When reusing graphics state, test a new recording on the same command buffer,
a switch to a different buffer, execution of secondary commands, a static
pipeline change and an offset beyond 32 bits. Preserve transparent depth
ties and confirm that a second traversal gives the same order. Check actual
gameplay images as well as counters. Skipped state changes alone cannot
establish a performance gain or identical visuals.

For grouped archive reads, test a replacement asset whose physical sectors
are no longer adjacent to its neighbours. Stop the group before a gap or
image boundary. Include a blocked priority request whose dependency becomes
available during the scan. Use a disposable user directory for each run.
Check an opt-in observer with the same binary across inputs and verify that
omitting the selection leaves the original files alone.

### Separate scene reuse from draw-call reduction

On Windows x64 with local III, Vice City, San Andreas and converted Liberty
City Stories data, keeping a visible-slot plan allowed a later view to reuse
road and world ranges without keeping pointers to old game objects. Compare
the classification and length of each block, include a partial final block,
and test an unchanged pattern with replaced entities. Keep the original
ordering for both passes. Exclude geometry that moves during pre-render from
static visibility rejection. Projected bounds alone can disagree with the
active level of detail.

Count retained ranges, combined descriptor writes, actual geometry draws
and replayed GPU command buffers independently. Joining adjacent descriptor
sets in Vulkan reduces binding work. Leave gaps intact and keep the dynamic
offsets with their uniform set. A retained CPU range does not establish GPU
replay.

In a local 1920 × 1080 test, timed input sometimes reached controller setup
instead of the opening objective. The menu produced valid presentation
timestamps. Inspect the first capture after the timing window, verify the
objective, match the final swapchain mode and reject a switch during the
sample. Exclude the readback and its wait. Never bridge two successful
presentations across a failed one. Repeat in reverse order when background
load or changing traffic could explain a difference.

### Separate simulation cost from presentation cost

In a local Windows x64 Liberty City Stories test, script diagnostics wrote
a command trace to disk during normal play. Time simulation and rendering
separately before changing shaders. Check whether a diagnostic file is
truncated and rewritten on every simulation step. Its final size alone can
hide repeated writes. Make tracing opt-in, then check elapsed game time,
mission state and the camera after disabling it. In this test, removing
logging alone left the opening sequence running at the sample point.
Verify the simulation clock independently at uncapped presentation rates.

For Vulkan depth rejection, reuse both in-flight slots with a cleared depth
buffer after an occluded frame. Include near-plane intersections, coplanar
geometry, partial edge tiles and a one-pixel opening. Read results after
the fence completes. A count of frames with rejections cannot establish
the number of objects saved or a speedup. Compare the same camera with
rejection enabled and disabled.

When depth rejection makes a view slower, check the CPU code building
indirect arguments. A mapped buffer can be host coherent and still be
expensive to read. In a local Windows x64 test on an RTX 5070, keeping
the pending count in ordinary CPU memory and preferring a host-cached
argument buffer improved the median in two views. The two changes were
tested together. Preserve a coherent memory fallback. Reset both counts
when reclaiming the slot, then check the count after rejected appends,
fence completion and slot reuse. Retest a cleared scene for stale culling.

Report interval median and whole-window throughput together. In one
six-second sample a single pause lasted about 198 ms. Its effect on the
median was small. Keep the affected sample and repeat it independently.

### Check which parts of a renderer can be reused

For San Andreas PC 1.0, [reSA](https://github.com/Polarrrris/reSA) credits
[sa_modern](https://github.com/Almamu/sa_modern) for game logic. That
lineage alone cannot establish plugin compatibility.
[ModernCore v1.5](https://github.com/xKumorio/ModernCore/tree/16f810b83e203f3a2bbe924ad970578c505693e6)
targets the x86 US executable and Direct3D 11.1. Check the executable
architecture and the graphics backend selected in the build. For an x64
Vulkan port, verify reuse separately for static scenery, animated objects,
effects and camera input between simulation updates.

In a Windows x64 trace review, the median of 26 GPU scene time averages
covering 240 frames each was 0.603 ms during outdoor gameplay. A target
of 2,000 FPS allows 0.500 ms per frame. Recording was active. Repeat
without capture at the same viewpoint and draw distance, then time each
pass before attributing the difference. CPU and GPU work can overlap.
The original plugin was not benchmarked in this check. Private traces
and game data are omitted.

For borderless Windows tests, create a private desktop and verify its name
differs from the input desktop before creating windows. Check the owning
thread of each window. Compare client pixels with the entire monitor
rectangle, including on scaled displays. In a Windows x64 fixture, both a
native window and an SDL 2.32.10 window reached 2560 by 1440 and kept
their taskbar styles through ten activation cycles each. Resizing only
the native handle left SDL's internal size stale. Set the SDL size too.
The private desktop has no normal Explorer taskbar. These checks cover
window eligibility and local activation only. Verify the taskbar icon
and actual return to a rendered frame separately.

For a shared frame limit, check for a second limiter in each original
loop. A wait-only fixture paced 165 intervals in about one second.
Include shared settings in benchmark comparisons and reject mismatched
limits. Measure presentation separately from timer accuracy. No game
inputs or private sources are included.

### Verify replay across simulation steps

Distinguish a cached image from cached geometry. A headless Vulkan test
on an RTX 5070 compared 6,144 pixels across six frames. It exercised
adjacent draws, an ordering barrier and changed colors on reused slots.
Repeat with invalid indices and an ordinary draw after rejection. A
failed cache lookup can still pass invalid data into a fallback. Keep
pending uniform changes alive until a valid draw consumes them.

For effects with a known pool slot, verify interpolation at both endpoints
and between them. Reallocate the same slot and make sure the new effect
does not inherit its predecessor's trail. Test repeated draws in the same
simulation step separately from updates to the simulation itself.

For Windows mouse input, leave an existing Raw Input registration intact.
Test focus loss with buttons held and nonzero motion on both axes. Some
input state reset methods clear buttons alone. Test an empty accumulator
while the game advances its input cutoff and a delayed packet arrives.
A synthetic concurrency test cannot establish physical mouse latency.

To test observation without moving the physical mouse, use an unswitched
desktop, a hidden native window and a hidden SDL window. Supply synthetic
motion and focus state, keeping the real message queues and device
registrations. Peek at the same message twice, remove it once and verify
one delta and an unchanged original message. Repeat after transferring
the mouse registration to a second thread in the same process. Check
that stopping observation leaves the new owner's registration intact.
This passed with SDL 2.32.10 on Windows x64. Buffered input that bypasses
individual window messages requires a separate check.

For particle quads, check screen and world vertex formats independently.
Only collapse identical corners, including texture coordinates and color.
Preserve triangle order. A headless Vulkan test on an RTX 5070 checked
6,144 pixels per format over six frames. Reusing the index and command
buffers does not establish that the GPU interpolates particle positions
or that an entire scene can replay without another CPU submission.

### Separate scene reuse from command reuse

Use independent controls for reusing the visible set and for replaying GPU
commands. Between world updates, move a rigid object and counter the camera
movement on a skinned one. Verify both positions in the rendered pixels.
Replace a mesh partway through and change the leading draw without moving
the remaining draw ranges. Check frame slots separately after their fences.

In a windowless Windows x64 Vulkan fixture on an RTX 5070, four world
updates and one mesh replacement produced five visible-list builds for
16 pictures. Disabling list reuse produced 16 builds. Separately, disabling
secondary command replay increased recorded multi-draws from 16 to 32.
All three cases submitted the same 74 meshes and passed pixel checks.
The results describe a fixture. They cannot establish game frame rates
or an independent rendering thread.

Invalidate lists when pool slots, area, projection, model ownership or
occluder membership change. A camera that stays still can still see a new
object enter the view when positions are interpolated before culling.
Compare the complete visibility output separately from sector membership.
A trace sampled only at powers of two can prove use but cannot give an
exact hit rate.

### Verify motion and draw ownership across threads

When testing a Vulkan renderer with an optional worker, queue alternating
moving and stationary draws with identical material rows. Clear the
producer's pose history, then drain the stream on a second thread. Check
that each moving draw carries a copy of the translation it needs. Keep
the original matrix valid for passes that fall back to their native path.
In a Windows x64 test, 32 of 64 queued draws carried motion. Disabling
motion gave zero. The test exercised the stream with a mesh-only consumer.

Check submit, presentation and overlap separately. Keep the queue
externally synchronized as described by the
[Vulkan presentation reference](https://docs.vulkan.org/refpages/latest/refpages/source/vkQueuePresentKHR.html).
In an RTX 5070 test a hidden window on an unswitched desktop presented
24 frames across two swapchains. Sampling the worker once at each simulated
tick observed no overlap. Deliberately holding mock driver calls open
established that overlap was possible. Neither test measures game FPS.

For visibility, check the shader's depth conversion before rejecting
objects against clip planes. Retain uncertain near-plane intersections.
Refine a coarse depth tile at object boundaries and test a one-pixel
opening. After clearing depth, only completely off-screen cases should
still be rejected. For HUD and particle reuse, alternate two frame slots,
recolor, remove and reverse overlapping draws, and compare every pixel.
In the same GPU fixture, all 30,720 pixel comparisons across 30 pictures
passed. For input, reverse immediately after a pitch clamp, then change
focus between sampling and presentation. Carry only the accepted turn.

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
zero-based pixel centre at `x` maps to `W в€’ 1 в€’ x`. Undo display scaling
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

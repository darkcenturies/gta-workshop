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

With HD options off, one overlay restored a weapon icon to its original
size but inherited an HD radar pointer and glyph sheet from a modified
base. Crop the original frame at native resolution. Trace each texture
through the active layers. Compare its dimensions and native bytes or
decoded pixels against a verified original and each candidate source.
Even when the game honours the selected profile and the original texture
hashes match, compare the active HUD switches and visible counter colours
with the intended reference preset.

A later dictionary can overwrite a named texture while its mod stays
enabled. Override one entry in a synthetic two-texture dictionary. Test
both loose files and streamed archive members at lower, equal and higher
priorities. At startup and after each live rebuild, compare both entries
with their expected sources, including the untouched texture.

For weapon icons, trace the equipped slot through the model ID to its
texture dictionary and sprite name. The animation group can have a
different name. An unused dictionary may still parse correctly even when
its pixels decode as stripes. Inspect every slot on a contrasting field
and check the armed result with ammunition visible. Compare the native
raster size of the unarmed icon with each weapon at the same draw size.
For a native port, record the source archive, dictionary, raster name
and dimensions for each slot. A single HUD can mix multiple resolutions.
Compare each complete native texture chunk with the packaged copy, including
mip levels and sampling flags. A larger output size alone cannot prove
that a higher resolution source exists. Label any reconstruction separately.
Check thin barrels, gaps, trigger guards and shared frames at the target
resolution. Verify that unrelated rasters remain identical.

For PNG replacements, inspect the alpha channel separately. Hidden RGB
can look like guide lines or a white box in a viewer that ignores alpha.
Composite the sheet on light and dark backgrounds before choosing between
variants. Compare each decoded RGBA pixel with the packaged raster after
accounting for channel order. Check the visible footprint within each
cell as well as the sheet dimensions. A narrow colon can touch a digit
even when every cell starts at the correct coordinate. Capture the clock,
wanted stars and partial meters at gameplay scale.

For a sharp source that looks jagged in play, check the destination
rectangle in physical pixels. Test a square sheet on a square quad at
its native size. On a pre-transformed D3D9 path with no prior correction,
[align texel centres to pixel centres](https://learn.microsoft.com/en-us/windows/win32/direct3d9/directly-mapping-texels-to-pixels)
by subtracting half a physical pixel from each vertex coordinate. Apply
the offset once. Compare thin diagonals at the same camera and resolution
before replacing the art. Retest at other resolutions if the UI scales.

For a rotating marker stored in a smaller atlas cell, check the importer
before changing the sampler. Skipping rows and columns can leave steps
that rotate with the marker. For a white silhouette, integrate source
alpha over each destination pixel and verify the decoded coverage. Check
the border separately, since it can use a different texture dictionary.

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

If PrintWindow reports success but returns all-black pixels, inspect the
presentation surface. In a windowed x64 OpenLCS test (executable SHA-256
prefix `0ff55d41`, D3D9 through DXVK 3.1.1 at 1280 × 720), the
[LunarG screenshot layer](https://vulkan.lunarg.com/doc/view/latest/windows/screenshot_layer.html)
from Vulkan SDK 1.4.370.0 captured menus, gameplay and the pause map on
the same unswitched desktop. Set these **only in the test child** with
the matching signed layer and manifest, and an empty output directory.

```text
VK_LAYER_PATH=<layer directory>
VK_INSTANCE_LAYERS=VK_LAYER_LUNARG_screenshot
VK_LUNARG_SCREENSHOT_FRAMES=200,420,600
VK_LUNARG_SCREENSHOT_DIR=<output directory>/
```

Record frame numbers and timestamps. Menus and gameplay advanced at
different present rates here. Sample both sides of each transition and
check stable frames after the fade. Compare equal pixel crops at the same
resolution. In this test the menu slider colours agreed with source
constants, while visible HUD colours differed. Check the texture and
blending before drawing conclusions from constants. Exclude capture
runs from timing comparisons. No game files or captures are included.

### Capture a two-tone backdrop

For a silhouette, save the full scene and the depth test from the same
camera before drawing the HUD. In a capture build, preserve scene depth,
clear only the colour target and draw a lighter full-screen quad with
depth testing on and depth writes off. Pick the threshold for that camera
projection. Check thin cables, transparent surfaces and distant roofs
against the full frame. A visible object that never wrote depth can
disappear from the silhouette. Record the camera, clip planes and cutoff
with the selected frame. Test the final crop behind a long label and
a scrolled list. Keep the capture pass out of the playable build.

For a paletted reference, read the palette in the native raster format.
Use its entries to colour the two regions of the new shot. Record the
dictionary, texture and indices so a different shot can reuse the same
colours. Keep the optional artwork in its own module. Check that a
recursive build rule did not also link the resource into the player.

Check HUD opacity over both bright and dark scenery. Preserve the source
alpha and apply the HUD fade once. Include an empty ammunition area,
partial meters and a highlighted prompt with a remapped key. A plain
string can pass while formatting codes send the prompt to another font.
Exercise the menu and HUD independently with each disabled in turn.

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

Check motion inside short cuts as well as across their boundaries. In a
30 fps GTA III PC driving montage, the first, middle and last pictures of
one half-second insert matched the intended source. Yet 13 of the 14
adjacent pairs showed almost no change. Reviewing the source revealed a
stationary driver. A second take showed passing traffic through the same
car's windscreen. Inspect the shot before deciding whether a hold is
intentional or a capture fault.

To repeat the check on permitted material, decode the delivery file with
OpenCV (tested with 4.13.0), downsample to 480 × 270 with `INTER_AREA` and
compare consecutive 8-bit frames using `cv2.absdiff(a, b).mean()`. The
threshold here was 0.03 on a 0–255 scale. Treat it as a review cue for
this encode. Exclude titles and fades, and isolate the moving panel if
an animated caption could mask a hold. Check decoding separately with
`ffmpeg -v error -xerror -i edit.mp4 -f null -` (tested with 9.0.1).
This offline check says nothing about current engine frame pacing.
Game footage and source recordings stay with their owners.

For a moving camera that starts far from the player, inspect the first
frame for missing spans of track, bridge supports and shoreline props.
Record the camera position, field of view, model cutoff, sector scan
radius and first frame with the detailed model present. A longer far
clip can leave the sector scan unchanged. Compare a cold pass with the
same path after loading the camera sector. Repeat with the scan radius
matched to the camera's detail multiplier. Changing both at once tests
the combined remedy but cannot identify which one fixed a particular
object. Check frame cost at high multipliers because the area scanned
can grow faster than the radius.

When inspecting striped clouds, compare the same flight with and without
local airflow. Check whether sample positions repeat along each camera
ray. Varying the phase between integration steps can reduce parallel
bands. Inspect moving footage for grain and check that the disturbance
remains visible against the undisturbed cloud.

For a solar shaft test, keep the depth buffer clear and put a dense cloud
between the camera and the sun. Clouds blended over the sky can leave
scene depth unchanged. Compare the projected solar disc with a second
sample outside the forward scattering lobe. Test a gap, a covered disc
and a sun outside the frame. If two passes estimate extinction through
the same droplets, check that they do not count that water twice.

### Capture the shipped player with its default settings

Match the executable hash to the installed build. Start from the packaged
preset in a fresh test directory. Compare that preset with the active
components reported during gameplay. A saved selection can differ from
the defaults. A glow around a streetlight alone tells you very little
about reflections. Check the game clock, weather and road surface as well.
In one take the lamps came on at 19:00, two game minutes after the edit
cut away. Check the unused end of the shot before changing any settings.

On Windows x64, a GTA III re3 player using D3D9 through DXVK 3.1.1 on an
unswitched desktop produced a timed sample roughly every 100 ms. To record
motion at 1920 × 1080, the test used [LunarG's screenshot layer](https://vulkan.lunarg.com/doc/view/latest/windows/screenshot_layer.html)
from SDK 1.4.370.0 for that process only. Set `VK_LAYER_PATH` to the layer
directory, `VK_INSTANCE_LAYERS=VK_LAYER_LUNARG_screenshot`,
`VK_SCREENSHOT_FRAMES=0-700` and `VK_SCREENSHOT_DIR` to a new directory.
Budget about 6.2 MB per uncompressed frame. The short run produced 401
presented frames, matching the player count.

Match the RGB pixels of each timed sample to the presented frames. Parse
the PPM headers first because equivalent headers can use different
whitespace. Discard ambiguous matches such as repeated black frames.
Interpolate the frame index between unique matches at each 30 fps output
time and select the nearest real frame. Reject a take if the selected
indices repeat or move backwards. Two walks yielded 95 distinct frame
indices each. A further take failed that check. The walks used automated
controller input and give no evidence about manual driving. The player,
recordings and per-run logs remain private.

Keep the approved master digest with the edit list. For a partial recut,
compare the untouched video and audio packets and decode the entire file.
Matching packet hashes outside an insert cannot detect incompatible H.264
parameter sets in the insert. Check stream configuration before joining.
Review thumbnail lettering at small size and label illustrated artwork
separately from gameplay evidence.

For a GTA III end-credit roll, check every name, accent and role against
the approved list. Test the fallback font on the longest lines. For two
columns, measure the visible lettering on each side of the gap and balance
the outer margins. Check both edges of the widescreen frame and any
narrower crop. Watch the export at normal speed to confirm each name
stays readable and the last line clears the frame before the cut.

For replacement audio, measure from the first frame’s timestamp through
the end of the last frame. Multiply that span in seconds by the sample
rate and round once for the sample count per channel. Compare decoded
pictures before and after with `ffmpeg -v error -i edit.mp4 -map 0:v:0
-fps_mode passthrough -f streamhash -hash sha256 -`. In a 15-frame test
at 30 fps, a silent replacement yielded 24,000 zero samples at 48 kHz
and the picture hashes matched. Check that the export contains only
the intended mix. Listen for bleed from the original track at a known
cue and through the last cut, closing card and fade.

### Check what the camera draws before comparing frame times

Two GTA III re3 builds can return the same draw distance slider value
while scanning different amounts of the city. In a Windows x64 check on
26 December 2026, both used 1.8. A separate diagnostic pair held the far
plane at 12,000 world units and changed the nearby detail multiplier from
100 divided by the field of view to 70 divided by it. The mean sector
count fell from 424 to 221 across three views. The extra counters affect
timing, so use that pair to explain workload only.

To repeat the check on a licensed local installation, fix the time at
12:30 in sunny weather. Set the camera at (808.5, -940, 38.5) looking at
(857, -940, 32), then repeat with views toward the water and back along
the bridge. Record the camera matrix, actual clipping plane, active
components, nearby sector count, mesh draws and active pedestrians and
vehicles. Compare the effective detail scale even when the menus agree.

For timing, remove the diagnostic counters. The test used D3D9 through
DXVK 3.1.1 at 2560 × 1440 on an unswitched desktop with vertical sync
and the limiter off. Take a matching screenshot before sampling. Warm up
for 240 frames per view, then read `QueryPerformanceCounter` at the same
point in 721 consecutive frames. Divide 720 by the elapsed seconds for
throughput. Count individual intervals over the frame budget separately.
Two passes yielded 4,320 intervals per build. Exclude runs with overlapping
compilation, a competing game or an incomplete exit. This measures
offscreen throughput. Driving and displayed frame pacing need separate
tests. The instrumented executables and captures stay local.

For a material simulation, record a normal traversal and a controlled
stress scene separately. In the stress scene fix the inlet rates, ignition
time, camera, door state and actor path. Use the same time step for both
builds. Verify the actor's world position after interpolation and sample
the field origin alongside it. A detached camera can show the right street
while the active volume is still at the original spawn point.

Capture diagnostic colours first. Disable frame readback, file writes and
diagnostic drawing during timing. Keep interval samples in memory until
the last frame. Warm both builds and alternate the order of paired runs.
Compare each scene only with itself. A clock advancing at a fixed rate
sets the simulated duration and says nothing about rendering throughput.

Measure normal playback separately. A capture clock advancing by 1/48 s
per draw at 144 draws per second asks the simulation to advance three
seconds every real second. For a gameplay rate, advance the camera and
emitters by elapsed game time, disable readbacks and log the wall time,
game time and logic ticks over the same interval. Confirm the clocks agree.
When isolating a render pass, identify any nested passes it also suppresses.
Use the complete effect for the final timings and compare the same view at
the same simulation timestamps in a separate visual run.

Count unique sector addresses across the normal and priority passes.
In a follow-up check every priority sector was also visited by the
normal pass. Adding the two totals would overstate the area covered.
At frame 960 in each view, record occupied world pool slots, loaded
streaming IDs and the renderer's main visible list separately. Include
the number of queued requests. The same model can occur in many places,
and a placed building can be outside the camera view.

With the same nearby scale and population range, changing only the
distance limit for low-detail buildings reduced the west-facing
bridge view from 562 visible entities to 393. Both runs visited
214 sectors and tested 900 large building entries in that view.
The camera far plane remained at 12,000. These are individual snapshots,
not draw-call counts. The renderer also has separate transparency queues.
If a timing harness replaces the normal gameplay check, restore menu
verification before sampling and run the movement and capture check
afterward so that the normal shutdown can validate the result.

Check the spawn ranges separately from the density sliders. In one
GTA III test scene, 1× for both ranges gave 2 pedestrians and 21 vehicles.
With the same density, 1.5× for pedestrians and 2.5× for vehicles gave
23 pedestrians and 31 vehicles. The near and far clipping distances
stayed the same. Treat those counts as a scene check, since the camera
and traffic simulation also affect which actors are present.

Check the Display page with the original text dictionary and all mods
off. A menu theme can supply labels missing from the base game. For a
reload check, record the values the game wrote and read them back on a
second launch. If a test launcher recreates its settings file, supply
the saved values to its test profile after that reset and verify the
active ranges in gameplay.

For profiles with different defaults, leave the settings under test
out of the launcher's video fixture. A fixed draw distance in that file
can hide the preset's initial value. Check a fresh launch, a saved
override and Restore Defaults. Then change one named preset, open a
second preset, and reopen the first using different letter casing.
Confirm that the first keeps its edit, the second keeps its own values
and neither changes the base profile or the location of save slots.

### Check the first and last control bindings

Reserve space for the title, help line and navigation bar before counting
visible rows. Keep action IDs independent of scrolling. Subtract the first
visible index when drawing both columns and the selection highlight. Add
it back when converting a pointer position to a row.

Test with enough actions to overflow the list. Scroll one step in each
direction, press End, open the last binding and cancel it. Capture the
selected row with its help visible. Check that the binding and help do
not overlap, then switch to a shorter list and check the thumb position.
A startup test that presses Down to measure responsiveness has already
moved the selection. Record the initial row before sending that input.

### Comparing the same building on two maps

Scout the entire camera path on both maps. In a GTA III PC x64 re3
capture test (D3D9 through DXVK 3.1.1), a clear view of an avenue on
one map put the camera against a wall on the other. A second start
position crossed a tree canopy. Starting beyond the tree kept the
street visible through the original arch and down the open avenue.

For a moving split, record the eye position and target path, field of
view, weather selection, game clock and frame index. Run both passes at
the same simulation step and align by capture frame after settling.
Here, the logged camera coordinates at 0.01 world unit precision and
the clock to the minute agreed across all 162 frames of each of four
30 fps paths. Check the first, middle and last pictures against a fixed
feature such as the far tower or the kerb. Equal clock readings still
produced different lighting. Traffic and walkers varied between takes,
so one crossing cannot establish a change in population density.

When a reference may appear only beside its counterpart, start on the
split and wipe toward the new view. Check the first frame of every cut.
For a 1920 × 1080 GTA III PC edit, the reference occupied the leftmost
0–960 columns. Rebuild the expected picture from both source frames
and the divider position. In OpenCV, sample every fourth row and column
between rows 190 and 849, excluding the divider and captions. Across
1,155 gameplay frames the largest per-frame mean absolute difference
after H.264 encoding was 1.8 on an 8-bit scale. This measures agreement
with the edit plan. Inspect labels, timing and the plan itself separately.

Check short flashes against the camera original. In one GTA III PC
street view a pedestrian appeared for just two frames at 30 fps. A
six-frame strip of the same shop window showed the same flash in both
the capture and the edit. The full-frame motion check had passed. Using
an earlier section of both camera passes and moving the cut one beat
earlier kept the walking speed unchanged. Check the same six delivery
frames again and inspect both sides of the new cut. This fixes the
edit only. The cause of the brief appearance in the game is unresolved.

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

### Keep a gameplay edit locked during a music change

Copy the video stream when replacing a score. Compare encoded video
hashes and check presentation times separately. An offline 30 fps test
kept all 1,200 frames and the same H.264 stream hash. Check the first
downbeat, the last title hit and the end of the decoded audio together.

If the last chord arrives before a title reveal, look for a quiet
break before the chord. In a second offline test, extending that break
by 11,520 samples per channel at 48 kHz shifted the chord by 240 ms.
Short fades kept the splice quiet. Only the already silent end of the
tail was shortened. The final AAC decoded to 1,920,000 samples per
channel and the video packet hashes and timestamps matched the original.
Listen across the splice and through the end of the decoded export.

For a score with a vocal pickup, mark the first consonant as well as
the first downbeat. In a separate 30 fps test, anchoring the beat to
the day-to-night cut left a fragment of the preceding syllable at the
start. Moving the incoming fade later removed it without moving the beat.
Listen from the very beginning after the final encode. Matching duration
and picture hashes cannot detect a cut through a word.

When replacing a gameplay shot as well, keep source intervals half-open.
Check for overlap against every later use of that capture. In one PC
test a new 58-frame insert reused the first 14 frames of a later shot.
Moving the later source in-point preserved the timeline and eliminated
the repeat. Decode the boundaries and compare the replacement with the
cropped source. A fresh lossy encode changes even untouched packet hashes.

For a reusable loop, count whole bars from the downbeat. Crossfade the
end into the pickup immediately preceding the start. This keeps the
downbeat intact and the period exact. In a 96 BPM test, twelve bars of
4/4 took 1,440,000 samples per channel at 48 kHz. Decode several repeats
and listen across the boundary. A small sample jump alone cannot rule
out a doubled drum hit. In-game transitions require a separate check.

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

For a fixed tempo, round each cut from the same music entry frame using
`entry + round(beat × fps × 60 / bpm)`. Rounding a single beat at 122 BPM
to 15 frames and repeating it 76 times at 30 fps puts the final cue
19 frames late. For moving comparisons, mark when the wipe finishes.
Slip the source in point to put passing traffic on a cue at normal speed.
In a GTA III PC edit, 16 checks against the absolute grid were within
11 ms. Cross-correlating the edited score with the decoded 48 kHz AAC
mix around those cues found no sample offset. This checks audio alignment
separately from video frame rounding. Listen again at every score splice.

For a pickup between frames, anchor the grid to its exact time and round
each cue once with `round(fps × (pickup_seconds + beat × 60 / bpm))`.
Trim both ends of a continuous take around the action so it lands on that
frame at the original playback speed.

For a portrait replacement, compare the face against the cast sheet
and inspect the portrait crop throughout the shot. Animated text can
hide a missing or static face in a full-frame motion check. In a GTA III
PC edit, a keyframe at the end of the opening card let us replace just
the card. We compared decoded video hashes from that cut onward and
used the packet check below with `-map 0:a:0` for the entire soundtrack.
Both matched the original edit.

When replacing sound alone, map the intended stereo mix explicitly and
copy the video stream. Run `ffmpeg -v error -i edit.mp4 -map 0:v:0 -c copy
-f framehash -hash sha256 -` on both files. Matching packet timestamps
and hashes preserved the 1,328-frame picture edit in one GTA III PC test.
Check the decoded audio independently. At 48 kHz and 30 fps, inspect the
first 1,600 samples per channel for an unintended silent lead. Listen
through the last title as effects may already be in the source recording.

An audible first frame can still sound like a long fade. In the same
edit a 115 ms fade led into a sparse passage. FFmpeg's `ebur128` filter
measured the first four seconds at −18.3 LUFS and four seconds of the
main rhythm at −14.4 LUFS. Starting on percussion brought the opening to
−13.2 LUFS with the same picture timings. Compare equally long windows
and listen to the transition. These values describe one mix.

If the opening rhythm feels uneven, check the logo lengths against the
downbeats. At 122 BPM two beats last 29.51 frames at 30 fps. Cutting at
frames 0, 30 and 59 put both logos inside one bar. In this example the
first gameplay frame was a keyframe. The remaining 1,256 video packets
kept their hashes and shifted earlier by exactly 13 frames. Compare
timestamps as well as payloads across the splice, then decode through it.

To check bass clarity, compare the same beats before and after mixing.
For one dance track the 90–175 Hz band rose 5.8 dB between kicks and
0.6 dB during the attack. The RMS windows covered 45–91% and 0–15% of
each beat respectively. Choose windows by listening to the actual rhythm.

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

Use plain startup labels such as “Checking files” and “Loading mods”.
Advance the bar as each file or step finishes. Stage engine and mod pack
updates separately, alongside the working installation. Keep saves,
settings and user mods outside the replacement set. Verify file hashes
and test each supported pairing in gameplay before switching versions.
Interrupt an update on a test copy, roll back to the previous pairing
and confirm that the same profile still loads with its data intact.

Keep routine update checks read-only. Show one status and one next action.
If the selected channel is empty, say “No releases yet”. Show “Up to date”
only when the installed version matches the latest compatible release.
If migration would overwrite a local change, name the affected file and
ask which version to keep before writing anything.

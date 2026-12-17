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

## Review record

Record question, version, rights, prior finding, evidence type, input hashes,
tool revisions, changed variable, unaffected control, reproduction, observed
result, failed alternatives, remaining uncertainty and rollback. Report
source checks, export, reimport, installation, actual playback and
distribution separately. Return the reusable result and limits to the
[catalogue](CATALOG.md) without the restricted inputs.

# Map editing field guide

A screenshot can tell you where a wall ends. It rarely tells you whether a
car can pass underneath it. Start with the problem you can reproduce.

| What you see | First comparison | Worked case |
| --- | --- | --- |
| The building looks right, but the ramp is blocked | Cross-sections at both travel heights | [Police headquarters](#police-headquarters) |
| The lawn looks smooth, but people or pickups float | Ground, collision and scripted heights in world space | [Liberty Campus](#liberty-campus) |
| A car bumps or a strip changes colour at the driveway | Heights on either side, material, UV scale and vertex colour | [Hospital driveway](#hospital-driveway) |
| A sign floats or windows vanish at distance | Placements, supports, dictionary and foreground occlusion | [Chinatown street](#chinatown-street) |
| Two previews put different buildings on one corner | Camera direction, model instances and independent source dates | [Portland chronology](#portland-chronology) |
| A bridge connects in plan but drivers turn too early | Tangent, slope, lane exits, traffic graph and radar | [Vice City bridge](#vice-city-bridge) |

Use the [review sheet](#review-sheet) before the first edit. Each case below
identifies a test, a measured example and a remaining gameplay question.
Measurements describe individual builds. Choose tolerances for your own scene.

## Start with the running version

1. **Identify the target.** Record the game, executable revision, platform,
   renderer, map date, enabled mods, priority and save state. Give every
   affected profile its own row. Include a control with the change disabled.
2. **Trace the winning files.** Start at the loaded DAT resource list. Follow
   the IPL placement to the IDE definition, DFF mesh, TXD texture dictionary,
   distant model and COL collision. Include archive members, loose files and
   merged records. Record which source won each conflict. A file on disk
   may never reach the renderer.
3. **Choose the smallest owner.** Reuse a nearby road edge, storefront,
   surface type or light where the reference supports it. A model edit
   affects every instance using that definition. Count those instances
   before changing one corner. A placement edit has a different scope.
4. **Freeze a control.** Record the input hashes, coordinates and orientation,
   camera position and target, field of view or orthographic scale, image
   size, weather, clock, effects and a route to replay. Preserve the editable
   source separately from the exported game files and preview scene.

| Target | Check before transferring a technique |
| --- | --- |
| GTA III | Resolve the active island and any campaign overrides. Confirm the loader's quaternion convention against a known corner before converting coordinates. |
| Vice City | Verify placement and path formats against this host. Trace the shore, water, street graph and map tiles independently. |
| San Andreas | Inspect text and streamed binary placements, interior and LOD relationships, and the installed collision format. Re-establish the tests on SA before reporting compatibility. |

The examples cover classic PC GTA III and Vice City derivatives. SA is a
transfer checklist. No SA map was tested in this review.

### Check the local box before projecting it

Use the [bounds reader](../../tooling/source/workshop/deploy/world3d-bounds.py)
on the winning DFF bytes. Compare twice the reported half extents against
the first morph target's vertex spans per axis before applying placement.
The reader floors each half extent at 0.05 for picking. A narrow or flat
panel can therefore be larger in the picking box. Keep that margin out of
measurements. For the classic paired IMG and DIR format, resolve the entry
first and call `model_shape(data)` directly. The archive scan expects VER2.

Run `python tooling/source/workshop/deploy/test-world3d-index.py` to check
the [version boundary](../../research/gta3-native-methods-2026-10-11.md#portland-chronology).

## Measure a reference

Use the original pixel dimensions. Enlarge small crops with nearest-neighbour
sampling for counting. Keep a second copy at native size for judging the result.
Mark the visible endpoints and record which ones are obscured.

- Use landmarks on the same plane. For example, a 24-pixel opening on a
  120-pixel wall measures one fifth of that wall. If the surveyed wall is
  15 units wide, the estimate is 3 units. An endpoint uncertainty of one
  pixel at each end gives roughly 0.25 units of width uncertainty with the
  wall held fixed. A nearer pole is a poor ruler.
- Fit perspective using the road edges, roofline and at least one independent
  landmark. Reserve another point to test the fit. Use a second angle to
  distinguish a setback from a dark texture. Label obscured faces as inferred.
- Compare matching crops with identical projection and illumination. Start
  with geometry, then compare colour in shadow, midtone and highlight. Log
  sample coordinates and patch sizes. A bright sky or passing headlight can
  overwhelm a single pixel.

### Check a partly hidden shop from both streets

In an offline GTA III PC street study, two views of a sign constrained the
height of its end panel and the lettering along its street face. A
second test brightened the arcade trim. It helped one night view and made
several other views worse. Compare each camera separately before accepting
a shared material. Broad changes to baked lighting are particularly risky
when the source contains passing lights.

1. Keep the camera, frame size, atmosphere and time fixed across the two
   renders. Record which settings were estimated. Render a second buffer
   containing the model and material visible at each pixel.
2. Trace the vehicles, characters and transient effects on the reference.
   Keep the same exclusions in both comparisons. If excluding sky by model
   ID, freeze the **original** mask. Otherwise deleting a building could
   remove the very pixels that would reveal the mistake. Inspect the complete
   image alongside the masked comparison.
3. Measure absolute channel and luminance differences against the photograph
   for each render. For a separate alignment check, measure distances from
   each reference edge to the nearest render edge and repeat in reverse.
   In this test the mean distance was capped per sample at 12 pixels and
   the share within two pixels was also recorded. Repeated window patterns
   can produce close edges on the wrong floor. Check sill heights by eye.
4. Continue jambs, sills and display bays behind the obstruction using
   repeated dimensions on that plane. Label those parts as inferred. A
   second camera can disprove a plausible guess. Check distant views for
   changes in unrelated openings, even when the average error falls.

One 640 × 448 shop view improved from 46.63 to 30.99 mean absolute channel
levels on an 8-bit scale. Edge proximity improved from 54.8% to 67.3%, yet
the mean error in fine luminance detail rose from 12.91 to 13.47 levels
after subtracting an 11 × 11 Gaussian blur (sigma 2). These measurements
describe an estimated camera and a local OpenGL preview. Gameplay lighting,
collision response and historical accuracy need independent checks.

The local Python 3.11.8 study used NumPy 1.26.4 and OpenCV 4.13.0. At Workshop
revision `5432e1e` it called `model_shape(raw)` in
[`world3d-bounds.py`](../../tooling/source/workshop/deploy/world3d-bounds.py)
and `use_native_material_groups(geometry)` in
[`preview_materials.py`](../../tooling/source/workshop/production/preview_materials.py)
on exported models. The
[`native_surface_properties(raw)`](../../tooling/source/workshop/production/surface_properties.py)
probe ran only on copies with packed version `0x0c02ffff`. It checks a
specific layout. Preserve the source surface values when testing unrelated
geometry edits. To exercise the public readers run
`python tooling/source/workshop/deploy/test-world3d-index.py` and
`python -m unittest tooling.source.workshop.production.test_preview tooling.source.workshop.production.test_surface`.
Game-derived inputs, screenshots and integration code stay local.

### Verify the streamed view

A follow-up on GTA III for Windows used a local re3 Direct3D 9 build and
the Workshop readers above. The same wall initially appeared softer in
game than in the preview. At a fixed pose its windows sharpened when the
wait after loading the scene increased from 35 to 185 frames without a
texture edit. These are sample timings. Repeat the capture until the
target detail settles on the machine under test.

1. Launch the real profile. Compare the selected model and texture bytes,
   placement files and individual collision records with the intended
   inputs. A simulated mount accepted a priority outside the loader's
   range and missed a conflicting texture. A collision overlay also
   failed when the underlying sector was absent at load time.
2. Log the pose, projection, clock, weather and crop. Repeat the route
   in the same order. Check camera position and capture success per view.
   Keep gameplay movement tests separate from camera tests.
3. Use a sliding square at every valid origin for sides 1, 2 and 5.
   Average each RGB channel inside each square in each image first.
   Subtract the two RGB triples, then average the three absolute
   differences. Include a square only if every pixel passes the same
   frozen mask. A 6 by 6 unmasked patch has 36, 25 and 4 valid origins.
   Equal means can hide a reversed stripe, so retain the single-pixel
   result, edges and the two images.
4. Report both the selected feature and the surrounding scene. In one
   run, the error around a shop awning fell from 15.73 to 14.06 levels
   while the wider masked view worsened by 0.33. Check the reverse view
   before accepting a change to the depth of a sign. Traffic signals,
   changing reflections and streaming can affect the wider score.

The local Python and OpenCV comparison covered 26 reference views.
Thirteen additional inspection angles had no matching reference and
contributed no scores. The camera harness, licensed data and captures
remain local. These tests do not establish original camera parameters
or collision response at every edited object.

## Police headquarters

**Keep the lower route open.** At Torrington the upper parking deck and the
staff access passage occupy the same plan area. Trace the street down to the
alley, through the passage and back up the ramp. Slice across the entrance,
under the deck and through the ramp lip. Compare the lower floor, underside
clearance and upper landing separately. A highest-surface query selects the
deck even when the test concerns the passage.

The comparison camera used a 602 × 473 orthographic view, 42.8° horizontal
rotation, 33° elevation and 3.54 pixels per unit. That fit constrained the
silhouette. It could not establish the depth of the channel. The reconstruction
changed four of 145 collision records. Compare the other 141 by name and
content. Check the ramp again after any relighting edit. A long lit edge may
need a vertex at the neighbouring lamp to preserve the light gradient.

**Drive check.** Enter from both ends, turn under the deck and climb with a
long vehicle. Inspect the landing at night. A preview water surface does not
establish swimming, buoyancy or changes to the water map.

## Liberty Campus

**Separate a real opening from a hole.** Keep the subway visible as context
while editing the bank. Mark its intended cutout. Weld or compare edges by
their endpoints and heights. Group only the relevant terrain triangles,
project them into plan and check coverage, overlaps and connected components.
Exclude vertical walls from the plan test. Test those with vertical sections.

In the campus example, the terrain had one intended subway opening. The
entrance check found four central supports, two side piers and five open bays.
Cuts through the near mesh and collision also verified two recessed panels.
The distant model must preserve the main openings from the approach camera.
Keep neighbouring subway meshes out of the campus export.

**Follow the consequences.** For each mission object use
`new Z = new ground Z + (old Z − old ground Z)`. Select the correct floor
first. Two hall pickups kept their original clearance to within 0.01 units
after script quantization. Share the geometry across profiles, then test the
mission adjustment only where that mission and geometry are both active.
Test a fresh session and a prior save separately. A save may carry old positions.

## Hospital driveway

**Measure all three surfaces.** At Portland View the junction supplied the
painted stripe, slope, curb and texture scale. The driveway met the road at
Z 13.7827. The sidewalks met at 13.9327. Flattening the full edge would erase
the intentional 0.15-unit curb.

For each sampled point along the join, take a small step across it along the
road normal in plan. Intersect each side with the appropriate triangles and
interpolate Z. Fail on missing intersections. Test exact corner coordinates
too. On a slope, the two samples can differ slightly even across a smooth join.

| Surface | Pairs across the join | Largest absolute height change |
| --- | ---: | ---: |
| Near mesh | 399 | 0.00009253 |
| Distant mesh | 399 | 0.00007340 |
| Collision | 399 | 0.00009248 |

The samples were 0.001 units to each side. The local limit was 0.0002.
Five additional paths followed the direction of travel. These are geometry
measurements. Test actual wheels at low speed, diagonally and at speed.

**When heights pass but a stripe remains**, compare material assignments in
the RenderWare Bin Mesh, texture repeat and orientation, material tint and
vertex prelighting in that order. On this host the bank carried extra vertex
light. Adjacent ground used little or none. Check daylight and night before
changing the texture. A global colour filter changes the control surface too.

## Chinatown street

**Inventory the intersection from two views.** Give each pole, light head,
support, road sign and foreground statue its own row. Identify the foot of
each object and its owner. A notice in front of a shop can belong to a pole.
An occluded signal may reappear from across the street. Count retained,
moved and removed placements independently. The [earlier street review](../../research/gta3-native-methods-2026-10-11.md)
separated five Chinatown signals from four in another district.

For a crossing, compare the opposite arm of the same junction. Copy the
road's material scale and painted-line convention. Keep the curb arc, lane
marking and vehicle path as separate decisions. For a storefront, inspect
the return wall behind the awning, the glass and opaque panels, then the
texture used by the distant definition. Check the scene with competing map
layers disabled individually. Re-enable the intended stack for the final pass.

**Walk check.** Follow the curb in both directions. Look back from across
the street at the distance where the model changes. Check whether each sign
still has a visible support and whether vehicles obey the visible crossing.

## Portland chronology

**Start with the intersection.** In the [school bus picture](https://www.grandtheftwiki.com/File:SchoolBus-GTAIII-beta.jpg)
look past the painted box, under the railway. On the right, a pale end
wall has a dark base. Fire escapes continue along the side. From the
school car park looking across the block, that same building falls on
the left. A hospital package name cannot identify a building in a shot.

| Placement to check in classic PC GTA III | What distinguishes it |
| --- | --- |
| 733, `policeballhall`, and 784 | The school wall and its distance mesh sit beside the car park. |
| 906 and 907, `ind_maindrag2` and `ind_maindrag1` | Check the facing shops with 966 and 771 respectively. A timed light mesh may survive a daytime replacement. |
| 950, `ind_mainten5`, and 968 | The long block beyond the railway is centred near (1088.94, −747.69). Follow the long side and the short end separately. |
| 961 and 970 | The next block is near (1085.85, −663.76). Similar shop textures alone cannot distinguish the blocks. |

1. Reproject the intersection from two directions. One useful approximate
   camera is (1055, −847, 16.3) looking toward (1073.5, −792, 3.8) at
   80 degrees horizontal field of view. Check the crosshatching and the
   visible end of the hedge before judging the windows. The camera is
   a fit to the scene and has no provenance as a developer camera.
2. Count occurrences. In one alternate map, `chinabuilds05` appears at
   both (958.29, −655.50) and (1089.59, −750.69). A global substitution
   would change a second street. Inspect the active placement and
   distance model at each site.
3. Keep the [red school and PETROL shot](https://www.grandtheftwiki.com/File:Chinatown-GTAIII-prerelease.jpg)
   as a separate observation. It establishes a frontage combination.
   The [Rockstar retrospective](https://www.rockstargames.com/newswire/article/25o241181oaa23/grand-theft-auto-iii-your-questions-answered-part-two-911-the-gh.html)
   identifies the early bus image. Its publication date cannot date a build.
4. Record event, publication, file and capture dates separately. Group
   crops and exposure variants before counting sources. Compare a second
   independent angle, then a later control. A jacket, bus or police livery
   can persist across changes to the street.

**Check the alternative.** An aligned picture can still disagree on the
number of windows, road signals or upper floors. Record those differences.
The [field record](../../research/gta3-native-methods-2026-10-11.md#portland-chronology)
separates the evidence from the interpretation.

## Vice City bridge

**Join the road in three dimensions.** Use the two surveyed edges at the last
painted section to find its centre. Derive forward direction from a second
section. Compare both edges and the centreline immediately before and after
the join. Sample the full approach for sudden slope changes and check the
turn back onto the original road.

In a Vice City airport approach test the centre sample was near
(−1239.21, −1384.13). The route check sampled the centre and offsets of
±6.65 units at two seams. The allowed separation across samples 0.02 units
apart was under 0.15 units. Separate tests covered return paths, shorelines,
street lighting, building clearance and the saved route projection.

**Drive check.** Follow traffic off the original road and back, including
the far turn. Check the water edge from below, radar alignment at turns and
streaming on a second pass after reloading. A continuous road surface alone
cannot prove a connected traffic graph.

## Review sheet

Copy one block per target into the change review. Use the same camera and
route IDs on both sides of each comparison. Write **untested** for missing
evidence and name the next test. Keep game inputs and restricted captures
with the project that owns them.

```text
Game / edition / build / renderer / loaded profile / save
Question and observation that would disprove the proposed fix
Reference date, original dimensions, anchors and uncertainty
Observed details / inferred details / intentional departures
Winning placement, definition, near and far model, textures, collision
Unchanged neighbours and affected missions, paths, radar or water
Editable source and reproducible export command with tool versions
Camera and route IDs, clock, weather and effects
Before / after / disabled control, with evidence for each
Geometry tests, units, sample counts, tolerances and worst result
Installed file selection and merged record comparison
Live movement, distance transition, night, reload and second profile
Failures, outstanding tests and rollback result
```

## Evidence and tools

The [worked findings](../../research/gta3-native-methods-2026-10-11.md#map-field-checks)
record which results came from prior reviews and which were repeated.
See the [authoring catalog](CATALOG.md#authoring) and
[tool selection example](EXAMPLES.md#change-a-map-or-traffic-route).
[Ariane](https://github.com/Dryxio/ariane/tree/794477b2110439666b65c3754c9a8a340c455bfd)
documents world editing. [DragonFF](https://github.com/Parik27/DragonFF/tree/d17450e7b694044b3c23232f3d5300f9d5e2732a)
documents RenderWare model and collision support. Those are documentation
revisions. Check the actual exporter version and read its output back before
using it on a live map.

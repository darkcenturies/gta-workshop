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
| An arch fits the street but blocks the skyline in another view | Camera position, foreground coverage, road network and collision | [Bedford Point](#bedford-point) |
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

### Wrap the stonework around a stepped building

Look for a repeated two-floor unit. On Liberty Campus the central window
of each three-window group appears to have heavier trim on alternate
floors. The side facing the subway reads as pairs divided by pale masonry.
Those are interpretations of a small reference. Compare the corner from
both streets before choosing between a wider sash and two narrow ones.

1. Locate a thin highlight that runs under several windows. Record its
   height at both ends of each terrace. Fit each wing independently.
   In one reconstruction two repeats measured 8.691 and 8.090 model units.
   Applying the first spacing to the second wing misses the next terrace
   by 0.601 units, almost ten rows in a 128-pixel repeat.
2. Build one repeat from permitted stone, worn plaster and a short piece of
   horizontal trim. Keep the brightest line on the lip, a narrow dark edge
   below it and softer vertical staining under the sill. Blend the repeat
   seam into the shadow. Leave room for a brighter, cleaner storey.
3. For a Z-up mesh with a top-down raster, use
   `v = (row + 0.5) / height + (upper - z) / (upper - lower)`.
   Keep the values unwrapped until sampling. Count U along the wall,
   carrying the previous endpoint through each return. Check duplicate
   corner vertices for the same phase. Change spacing on a blank return
   when adjoining sections have different floor heights.
4. Keep glass, trim and masonry independently selectable. Reuse the
   wall behind open areas in a cutout. On an opaque model partition the
   wall around the insert. Two coincident surfaces can produce a diagonal
   streak through otherwise complete glass. Check coplanar coverage in
   wall coordinates, excluding the opposite face. Remove a triangle only
   when its whole area is accounted for. Compare the union before and after.
5. For each window compare its triangle UVs with its intended atlas rectangle.
   Deriving the rectangle from the damaged UVs would accept a cropped window.
   Check the exported float32 triangles again. A new split can collapse at
   storage precision. Rebuild mip levels with edge padding, inspect at
   street distance and compare the distant model at its actual switch.

The [array checks](TOOLS.md#test-the-wall-before-scoring-the-view) reproduced
the UV coverage of 258 openings per installation. Eight decorated windows
had 16 measured contacts with the stone strip. The worst offset in the
original model check was 0.0033 texel. These are construction checks.
A repeating strip can still look too heavy in the game.

### Match lawns and curved pavements

Separate the road edge, curb, walk, verge and lawn in plan. Sample sidewalk
width normal to the road and radially on the corner. Continue the path to
the bottom stair. Check that the two faded edges actually meet. On grass
use the adjacent turf scale, orientation and world origin across all pieces.
A change of origin can leave a sharp cut with identical texture names.
Use prelight or a shared fade material for pale strips and worn circles.
Inspect a flat-colour plan, then a shaded oblique view to distinguish
a missing face from an abrupt colour boundary.

Repeat the coverage test on collision. Compare each intended hole by
location and size. In a later campus layout, two straight runs sampled
151 times each gave widths of 4.599 to 4.600 units. The lawn occupied
eight connected patches within a 0.01-unit visual and collision tolerance.
An old check still counted a retired grass slot after it became vertical
trim. Resolve the current material names and face orientation first.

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

### Separate signs, glass and masonry

Identify the material behind a window by following its actual triangle
group into the dictionary. A dark patch might be dirty glass in front
of another building. Preserve the source alpha when fitting a new frame.
Compare the same view with that background present and absent. Inspect
from inside too. Check that the opaque frame still occludes the edges.

For an angled overhang record the top pitch, front lip, underside and
solid end cap separately. Reuse an existing profile only where the
reference supports it. A flat continuation around a recessed shop can
share its stone without inheriting the slope. For repeated chimney rings,
count the intervals from cap to base and compare a painted strip against
extra geometry at the intended distance.

For a partly hidden construction banner find the source artwork first.
Keep the top and bottom in one layout. Extend the panel if the tower
silhouette would otherwise be cropped. Label reconstructed copy and
verify the skyline, type size and line breaks in the projected sign.
A matching crop can hide an inverted or missing lower half.

### Keep the street readable at distance

Start with the loaded placement, then follow its model, dictionary,
distance partner, attached lights, signs and collision. Record all
placements sharing those resources. One audit of a modified GTA III map
counted 891 distant definitions across 7,707 placements. A targeted pass
changed 137 models with a net increase of 255 triangles. These are counts
for one build. Keep draw distances fixed during comparison.

- For a row of shops preserve a continuous dark backing and the depth
  of the setback. Keep the widths of individual displays. Carry the
  canopy trim along short returns, shade its end face independently and
  check that the roof cornice leaves the upper railing visible.
- Keep open metalwork on the near model. At distance compare a dark
  grate against the projected coverage of the original fire escape.
  Test a slow approach and retreat. Watch the roof silhouette, glass,
  storefront brightness, railings and any missing ground in the same frame.
- For an opening seen past another building, draw the sight line from
  both ends. A covered courtyard and a farther street can read as one
  dark gap. Preserve the uncertain destination as a hypothesis. Moving
  a tower to align its roof can put the base in a live lane. Hold the
  straight road centreline, check both sidewalks, then inspect the path
  graph, stop lines, lamp bases and driveable collision before moving it.
- After resurfacing, compare the rainy road as well as the dry road.
  A new surface can hide reflective puddles. For a pool keep the original
  translucent water plane, lower the lining and inspect the curved
  landing separately. For a shared canopy count supports at both ends.
  Removing a crane or shop must also account for separate signs and lights.

When a façade looks tint-shifted, compare flat textures, material tint,
vertex colour and timecycle independently. Sample the full width under
fixed lighting. A pale rectangle ending at the last interior vertex can
be an unfinished lighting gradient. Carry it to the outer edge only on
the selected wall. Preserve the recessed neighbour. A glowing night pane,
a transparent day pane and the frame may each have a different owner.

### Flicker at a recessed door

A dark stripe that crawls along a door frame when the camera moves can
come from the side wall sharing a plane with the jamb. Check the first
and last openings in a row and the join between two adjacent openings.

1. Read the exported float32 triangles. For each vertical jamb, find
   parallel walls near its plane. Include opposite winding in this
   diagnostic. A jamb and the end wall can face opposite ways.
2. Project both triangles onto distance along the wall and height.
   Measure intersection area. A shared edge is fine. An area test
   catches partial overlap even when the triangulations differ.
3. For an opaque recess, keep the front corners fixed and narrow the
   opening slightly at the back. Move the matching corners of the
   sill, soffit and door together. Check the seam at the next bay,
   the texture boundaries, collision and any separate night glass.
4. Repeat the test after export. Check the same moving view at a
   shallow angle in daylight and rain with post-processing held fixed.

In a local GTA III engine test on Windows with DXVK 3.1.1, the diagonal
stripes disappeared on the repeated approach. The within-model check
found no remaining overlaps for the tested jambs using a 0.2 mm plane
tolerance and a 0.001 square metre area threshold. Those tolerances
depend on export precision. Separate instances require a world-space
check. The local assets and captures are private.

### Across separate map objects

Check the loader before transforming vertices. In the GTA III engine
path reviewed here, `CFileLoader::SetRelatedModelInfoCB` removes the
atomic from its clump and assigns a new frame. Applying the old parent
rotation as well as the placement hid a pavement overlap in the first
offline pass. Confirm the world position against an in-game landmark.
Check animated clumps separately.

A repeatable static survey can use these steps.

1. Read each geometry once and expand the active placements. Include
   timed models, recording their hours. Keep the instance, mesh,
   material and triangle index with each candidate. Check repeated
   placements separately from repeated faces inside one mesh.
2. Use a spatial index of triangle bounds. Compare near-parallel faces
   in both orientations. Clip one triangle to the other in the plane
   of the first, retaining signed heights at the clipped corners. A
   range spanning zero can reveal a shallow crossing. A shared edge
   alone has zero projected area.
3. Group by gap, orientation and materials. Inspect same-facing opaque
   layers first. Check cutouts, paired leaves, interior walls, deliberate
   light layers and submerged surfaces separately. Pair counts do not
   measure visible flicker or unique wall area.
4. Test approaches across tile seams in motion. At forks, trim the
   later marking to the uncovered polygon and interpolate UVs per
   original triangle. At a straight barrier seam, let the visible
   panels meet edge to edge. Check the collision union independently.

In a local DXVK 3.1.1 test, visually flush barriers failed a continuity
check after placement rotation. Slightly extending only the solid
boxes restored the continuous perimeter. Recheck clearance to road
and foot paths after this change. Local maps and captures stay private.

### Light on the wall and on the road

A sign, its pool of light and its reflection are separate checks. In the
GTA III PC renderer examined here, a visible point source and a lit
sidewalk still left the road reflection invisible. Trace the order in
`RenderScene` for the target branch. In the tested
re3 path, roads draw before `CCoronas::RenderReflections`, with ordinary
buildings drawn afterward. A custom street with a separate traffic graph
can be classified as a building and paint over the entire reflection.
Verify the receiver draws once in the road pass. Keep the actual entity
type intact when the street has no path nodes.

Check a sign at pedestrian height from both ends of the street. A light
position offset into the air for pavement coverage becomes a floating dot
if it also has a visible corona. For a broad lightbox, let the sign itself
be visible. In the reviewed PC 2dfx path, zero corona size and distance
with road reflection off still allow point range and additive shadow
size to illuminate nearby surfaces. Reserve visible sprites for bulbs.

For an illuminated facade, clip a narrow light strip to the authored wall
triangles and interpolate its coordinates on the original plane. Give the
light layer a small outward offset, test at grazing angles and preserve
the daytime collision. Check the renderer's alpha cutoff before relying
on low alpha alone for a gradient. An additive material can taper its RGB
to black while keeping the lit texels above the cutoff.

Compare the same light at full detail and during distance fade. In the
reviewed re3 path, only the fading atomic selected the additive destination
blend. Normal alpha blending made the dark edges cover the windows.
Keep the depth test, avoid writing light geometry into the depth buffer
and restore the previous blend state. If the underlying facade is also
sorted as transparent, make sure it draws before its own light layer.
Two objects at the same origin can have identical sort keys.

On a private Windows re3 build with D3D9 through DXVK, matched dry-night
views showed the pavement pool in both draw orders. Moving the street
ahead of the reflection pass exposed the separate, camera-dependent
highlight. Verify an occluded lamp, a dry street, rain and noon separately.
Keep weather physics unchanged during the draw-order comparison.

### Follow the fitting around the corner

Inspect a timed object entry, the placed mesh, its vertex colors and
the alpha channel together. In the surveyed PC Vice City Washington
Beach mall, hotel and gas station examples, the light was separate
geometry. These meshes matched between a retail PC archive and the
inspected reVC installation. The same white texture could give a blue
canopy and two contrasting lines around a mall. It had a narrow center
and a wide falloff across U. Vertex color supplied the hue. The timed
entries used additive blending and ignored ordinary lighting. Verify the
individual flag meanings in the target loader before adapting the method.

For a new frontage, trace the lip, upright or molding on its own surface.
Choose the cross section once for the whole run. Carry the illuminated
center through both triangles and the return around the corner. With a
repeating shop texture, identify the hem in the source UVs and convert
the desired width in metres using the texture gradient on each face.
Exclude adjacent atlas cells, flat roofs and the doorway below the sign.
Check a moving view along the wall as well as a head-on view, then revisit
the same position in daylight. A continuous seam and unchanged daytime
geometry are separate tests. This was an offline mesh and source study
of the reference, with a separate in-engine check of the adaptation.

A long tube can still leave just one circular pool if its pavement
lighting comes from a single static shadow. In an adaptation tested in
a PC re3 build, intersecting the strip with its brightest texture
coordinate gave a centerline for each face. Project a soft profile
along those segments, adding the contribution of each piece at a join.
Use the final sidewalk triangles for the receiving surface and test
a corner, a curb and a raised shop apron. In the first test, a step
covered the light drawn at ground level. The top of the step needed
its own receiving triangles. Keep dynamic illumination of passing
actors and turn off the duplicate round pool only for covered sources.
Check the entire frontage from both ends and compare a daytime pass.
This is one way of adapting the surveyed geometry to a new street.

### Check the surface receiving the light

In the original PC Ocean Drive data, look up the daytime and nighttime
pairs for the hotel and the adjoining road as well as the separate neon
object. The night meshes for both the hotel and road carry saturated
pink vertex colors absent from their daytime counterparts. Their vertex
counts also change. Compare spatially matching surfaces before transferring
a color gradient. Copying colors by vertex index can put light on the wrong
face.

A clear night view in standalone reVC on D3D11 showed the color extending
from the entrance across the steps and into the road. To check a new
street, frame the same frontage twice. Look along the facade for color
on the columns and under the canopy, then step back across the road to
check where the falloff ends. Keep the time and weather fixed. A frame
alone cannot tell how much of the result comes from vertex colors, lamps
or the timecycle.

In a PC re3 adaptation tested through DXVK, the day and night names
used matching _dy and _nt suffixes, identical placements and a shared
texture dictionary. Keep one physical collider. Check both the indexed
triangle table and the Bin Mesh draw list when adding vertices. For a
strip that crosses a mesh boundary, sample the same world-space falloff
on both sides. A per-channel maximum avoids double brightness at joins.

The first bake flattened six very thin road triangles. Before bisecting
an edge, round the midpoint to the stored float precision and compare
both child normals to the parent. Retain the original face when either
child loses orientation or area. The second bake had zero collapsed
triangles and retained identical day meshes and solid collision data.
Moving views confirmed the night color on walls and pavement and a
daytime return to neutral surfaces. The exact clock transitions remain
a separate check.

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

**Challenge the location with a different feature.** A laundry and a shop
beside a rail crossing were initially assigned the same corner. Check the
order of the shutter bays, recessed door, produce window and double doors
along the west frontage of classic PC model 736. The rail crossing beside
906 is about 290 map units away. Reused signs and a replacement texture
at the guessed site can make the wrong camera look convincing. Keep the
rejected frame with its marks, then test the corrected view in the game.
An offline view may omit a scripted door.

## Bedford Point

### Fit the camera before moving the building

Two GTA III street photographs show an elevated view along an avenue and a
low view under steelwork. An early reconstruction put the covered opening
on the west block and added a vehicle connection to reach it. A better
explanation emerged when both cameras were tested against the unmodified
classic PC map.

1. Freeze the map. Find the striped awnings under 1750, the recessed shop
   corner of 1749, the arch of 1751 and the enclosed span of 1746. Fit the
   elevated view to several depths. A point anywhere along a vertical edge
   constrains its horizontal position. Give its unknown height zero weight.
2. Move to street level. Look west under the arch and check the same shop
   corner against the diagonal street beyond. Trace vehicle and pedestrian
   paths under the span. In this map the crossing runs near Y = −1121,
   about 51 map units north of the proposed link. The western copy of the
   arch was a location error. A second tunnel was unnecessary.
3. Keep the open-avenue film view separate. Test both display orientations,
   then project roof corners and check what occludes them. In one fitted
   view the retail middle block hid much of the avenue. Revealing an
   existing distant tower can explain a change in skyline without moving
   it. Hiding nearby meshes for diagnosis can also expose holes in the
   terrain. Inspect the ground before treating that test as a map design.

### Compare the road and the evidence for it

Trace both inner curb lines at the same image rows. Cast rays through the
samples onto the assumed road plane. Repeat at a second camera height.
Several frames from a pan help trace an obscured line, but rotation about
one viewpoint supplies no new baseline for triangulation.

In the [measured comparison](../../research/gta3-native-methods-2026-10-11.md#bedford-point-camera-and-ground-checks),
a tapered divider gave the smallest image error. A separately documented
layout had two 20-unit carriageways and a 10-unit paved divider. Restoring
that layout called for its original placements, lamps and sidewalks. The
taper remained an offline experiment. State which question the comparison
answers before choosing a variant.

- Resolve the active placement file and compare the rows inside the same
  boundary. A wider road can put old trees and signal poles in traffic.
  Check for these even if the road mesh and collision are stock.
- Trace each placed section to its model, collision entry and local path
  records. Transform road ends into world space. Check each for one mate
  on another section, then follow the connected components separately for
  cars and pedestrians. Every endpoint in the test joined, yet the west
  sidewalk formed a separate loop. Compare with the source layout before
  adding a crossing.

### Compare steps with the physical slope

At the rounded tower the visible stairs descended four units. Collision
already provided a continuous incline. A raised planting bed above the
stairs also had its own collision box. Editing only the visible surface
would leave an invisible obstruction.

1. Slice the approach, upper landing, descent and lower landing. Separate
   boxes from triangle collision. Identify the floor by its route through
   the section before sampling heights.
2. Sample the same plan coordinates on both meshes. Interpolate height
   inside each covering triangle. Flag uncovered points and compare the
   maximum absolute gap, including samples close to both ends. Check the
   intended face orientation independently for each format.
3. Compare the distant model, handrails and neighbouring ground. A smooth
   visible surface can follow the existing collision plane. Its appearance
   is an interpretation when a photograph cannot resolve individual treads.
   Walk both ways and try the transition at speed before claiming traversal.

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

### Extend the check past the bridge

Compare block lengths, lot depths, setbacks, intersection spacing and
building use to a nearby district at the same map scale. Distinguish a
coastline traced from an image from an authored street plan. Verify radar
and pause-map alignment using the bridge ends and at least one independent
inland point. Compare the ramp, shoreline, road network and water surface
as separate layers. A connected painted line says little about a vehicle's
ability to cross the join.

Trace a proposed walk as a polyline. Sum successive segment lengths and
report the straight-line displacement separately. A short chord may cross
a solid building. Test both driveways, the destination trigger and the
return journey. Keep projected travel time distinct from a recorded run.

For an elevated railway, check span and support placement separately.
Compare open spaces between sleepers, braces, railings and dark grating
from above and from the pavement. Inspect the vehicle path through bends.
Replacing a flat shape with open work changes both the silhouette and
the light reaching the street below.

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

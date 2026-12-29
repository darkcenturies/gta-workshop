# Native vehicle damage authoring findings

Question: which model structure lets an imported car use GTA San Andreas
1.0 US native panel damage, flying components and cracked glass?

## Engine evidence

Reviewed GTA Community's gta-reversed at revision
`204e610a53d002c26ec12b6f70ce1145f0f14219`:

- [VehicleModelInfo preprocessing](https://github.com/gta-reversed/gta-reversed/blob/204e610a53d002c26ec12b6f70ce1145f0f14219/source/game_sa/Models/VehicleModelInfo.cpp)
  sets the component damageability mask when both intact and damaged atomics
  are found under a recognized damageable component frame.
- [Automobile damage handlers](https://github.com/gta-reversed/gta-reversed/blob/204e610a53d002c26ec12b6f70ce1145f0f14219/source/game_sa/Entity/Vehicle/Automobile.cpp)
  switch visibility, spawn flying components and shatter the windscreen.
  Severe front bumper impacts can propagate to wings, bonnet and windscreen.

These are upstream reconstructed-engine claims, not executed runtime evidence
from this investigation. No native hook or ABI change was made.

## Local authoring observations

An owner-local imported car had doors, bonnet and hatch damage pairs, but its
bumpers and windscreen were merged into fixed chassis geometry. Deformation
and functional lamp materials alone did not provide those missing components.
Damaged door and hatch meshes still used intact window materials.

A private adaptation transferred existing faces into native dummy frames with
independent intact/damaged atomics. Readback verified exact intact normals,
UVs and raw materials, with position tolerance of 2e-7 m. Original frame and
collision records remained unchanged; untouched geometry chunks were compared
byte-for-byte. Face accounting and index checks passed. CPU previews of intact,
damaged and hidden components were inspected. A locally supplied stock car's
shatter material established texture naming and mapping; no stock payload is
published here.

Useful failure: comparing rounded vertex coordinates as signatures can fail
at rounding boundaries after subtracting and restoring a component pivot.
Follow original face indices and compare positions with an explicit numerical
tolerance, while keeping unchanged attributes exact. Another failure: parsed
DragonFF geometry extension objects cannot all be serialized directly; preserve
unknown raw extensions and rebuild only mesh-dependent structures.

## Reproduction and limits

With independently permitted inputs, inventory frame names, parents and
atomic geometry indices. Compare a local stock car's damage pairs. Check
collision piece identifiers and plugin configuration separately. Transfer
existing faces into recognized component pairs, compact vertices/materials,
recalculate bounds and read the resulting DFF back. Compare intact face
attributes in world space and inspect damaged and removed states visually.

This evaluation used Python 3.11, NumPy, Pillow and the installed DragonFF
parser/writer. The DragonFF checkout had no Git metadata, so its revision was
not established. Original DragonFF attribution remains with
[Parik27/DragonFF](https://github.com/Parik27/DragonFF).

The Dryxio authoring/native reference routes were consulted. The public
`workshop/tools/model-conversion/inspect_dff_asset.py` entry was inspected
(source SHA-256
`e50462ef55ed6ccd96afc4cc51b862d777ff0ecf7e25257813b17703a30dfb7d`);
it requires Blender/bpy and was not executed. The task-specific private
DragonFF readback and CPU renderer ran instead. CLEO AI was not applicable.

Continuous widebody shells lack artist-authored detachable seams. Transferring
whole faces preserves intact appearance but requires visual review of detached
edges; inner fracture caps are a separate authoring task. Native GTA does not
supply independent damage physics for every glass pane merely by adding a
cracked texture. Component-state cracking and pane-specific bullet/fracture
simulation are different scopes.

No game launch, impact test, repair test or plugin-combination runtime pass was
performed. Static results cannot establish flying debris, all collision damage
paths, independent pane breakage or runtime lamp behavior. Private source,
inputs, asset fingerprints, generated models and installation details are
withheld; only the reusable method and limitations are returned. Private
implementation source was committed and pushed before installation.

## Follow-up: removal exposed an unfinished inner body

The owner rejected the initial removal preview because it exposed missing
inner-body surfaces. Recognized component names and intact/damaged pairs were
necessary, but did not finish the damage-ready asset. The initial investigation
explicitly lacked inner backing; that limitation should have been resolved
before describing the model as ready for normal destruction.

A direct CPU comparison with a locally supplied stock Elegy showed its fixed
front carrier and rear body remain behind removed bumpers. Its front fenders
also remain on the chassis. GTA does not synthesize a new body surface when
an outer component is hidden.

Further face ownership inspection found inner wheel housing and undertray
faces assigned to removable skins. The correction returns those faces to
fixed body geometry and adds recessed bumper supports, a shaped rear body,
floor joins and short returns from actual shell boundary edges. Outward
wheel-housing faces are also needed: a correct inner-facing liner can still
vanish from an exterior view under backface culling. An inward-normal offset
for edge returns avoided visible protrusions caused by a simple longitudinal
offset at curved bumper corners. The rear floor was adjusted to leave exhaust
tips exposed.

Readback verified original restored positions, normals, UVs and raw materials,
unchanged collision and unchanged unrelated geometry. Six exposed support rays
hit the new front/rear backing rather than the distant cabin. Matched intact,
removed and backface-culled CPU previews were inspected alongside the stock
car. The private correction was committed and pushed. Gameplay verification,
flying panel backside appearance and exhaustive closure remain untested.

Reusable lesson: damage-frame validation must be followed by a visual audit of
what stays on the car and what falls off. Review both sides of inner panels,
not only an intact exterior or a two-sided renderer. Keep intentional wheel
and engine openings distinct from missing body surfaces.

## Follow-up: distinguish a damage enum from detachable bodywork

The owner also identified an inconsistent reference comparison: the stock
Elegy's fenders stayed on while the imported car's front wings were removed.
The imported fenders were returned to fixed components. Their redundant
damaged atomics were removed and indices compacted; readback confirmed all
remaining geometry chunks unchanged. A culled removal preview now retains
fenders while hiding the intended detachable parts. A native damage enum or
recognized component name alone is not a reason to make that body panel
physically removable. Select the intended parts from the actual reference.

## Follow-up: parity extends beyond damage frames

A read-only DragonFF comparison with locally available stock Banshee, Elegy
and Sultan found that a damage-ready import can still omit their embedded COL
shadow geometry, native paint-key materials, remap textures, tuning attachment
frames and scratch materials. Check the model and its registration together:
`carcols.dat` and `carmods.dat` are separate from the DFF hierarchy. These
differences are observations about the compared inputs, not requirements that
every GTA car must support every upgrade or paintjob.

Absence of COL shadow triangles does not prove that no shadow appears at any
graphics setting. Likewise, missing attachment frames should be recorded
without claiming their runtime consequences from names alone. Distinguish
component-state glass cracking from independent pane damage, and count active
geometry separately from stored intact/damaged/LOD alternatives when discussing
rendering cost. No game launch or runtime verification was performed. Asset
payloads, private inventory and product-specific counts remain withheld.

## Follow-up: apply native parity without discarding the supplied model

An asset-only preparation retained the supplied model's existing frame
transforms, exterior vertex positions/normals, occupant fit, physical collision
and light/steering chunks while adding the missing native authoring features.
Readback compared the original physics volumes/mesh exactly; a separate COL
shadow receiver used the existing authored body mesh. This receiver should not
be described as a guaranteed new cast-shadow silhouette across renderers.

For native recolouring, separate the colourable substrate from a white decal
layer. Baking paint and multicolour artwork into one diffuse map makes a later
respray multiply both. A single remap atlas can hold substrate, seam skin and
decal regions while extra decal vertices retain their original palette. Local
palette/mask data reproduced the supplied baked livery exactly. Colour-table,
upgrade-list and wheel-class registration were prepared alongside the model;
only actually authored upgrade compatibility was advertised.

Useful failure: negative/repeated UVs must be resolved before atlas placement.
Scaling an original wrapping UV directly into a quadrant samples neighbouring
regions. Clip triangles at periodic texture boundaries, interpolate their
existing attributes and verify unchanged geometric area before remapping.

Detached bumpers received inset inner skins and measured boundary returns;
other detachable parts retained authored interior lining. Damaged states gained
transparent locally supplied stock scratch overlays. Fixed quarter glass was
placed in the native fixed-glass damage group without inventing rear doors.
This allows shared cracking/removal, not independent per-pane bullet physics.
Material alpha must also be checked: native window-alpha removal skips fully
opaque materials even if the texture itself has transparency.

The same Python/NumPy/Pillow/DragonFF workflow performed bounded chunk edits,
geometry/texture readback, frame and collision preservation checks and matched
CPU previews. Two existing renderer clipping/depth regressions passed. Factory,
damaged, removed, resprayed, clean and inward-facing detached-part views were
inspected with backface culling. No game launch, garage/paintjob streaming test,
crash/repair test or plugin runtime pass was performed. Private implementation,
asset inputs/outputs and installation inventory remain withheld. The cited
GTA Community vehicle-material and hierarchy source is reconstructed-engine
evidence; compilation/readback and gameplay validation are different gates.

## Follow-up: scratch overlays need surface-aware mapping

Matched CPU views exposed a failure in whole-component planar scratch mapping:
an acceptable flat-door projection became long stripes over curved bumpers and
wrapped hatch surfaces. A component name does not define a single texture plane.
Preserve an accepted flat-panel mapping and correct only the rejected surfaces.

The correction used small square patches measured in model units, projected in
local tangent planes. Clip intersecting skin triangles at the patch rectangle,
interpolate their attributes, and exclude faces whose outward normals turn away
from that plane. Keep glass, trim, liners and underlying paint/artwork UVs out
of the overlay selection. This bounds texture scale and avoids projecting a
scratch onto perpendicular returns or unrelated spoiler surfaces.

The existing Python/NumPy/Pillow/DragonFF workflow read back the exported result
and compared untouched chunks, frame transforms, collision and the original
skin's positions, normals and UVs. Culled before/after close-ups covered each
changed component plus an unchanged door. The two existing preview-renderer
clipping/depth regressions passed. These checks establish a localized asset
correction, not physical damage behavior or plugin compatibility in gameplay.
No game was launched. Private source, asset payloads and installation details
remain withheld; the earlier dependency provenance and evidence limits apply.

## Follow-up: preserve angular damage instead of smoothing it away

A local stock-model comparison found that authored damaged panels combine
displacement, added topology and hard creases. Some alternate bumper atomics
also rotate relative to their shared dummy. Measure intact/damaged points in
that common basis and make diagnostic renderers honor frame rotations.

The first experiment used smooth interpolation of donor displacement samples.
The owner rejected its rounded dents because the reference showed triangular
folds. Exact paint UV matches and barycentric correspondence within the intact
UV chart can locate the original positions of added damaged crease vertices.
Disambiguate mirrored seams by spatial proximity and reject uncertain samples;
UV identity alone is not enough to match overlapping parts.

The corrected experiment used SciPy Delaunay control regions and piecewise
affine displacement. Clipping the existing target triangles at those region
edges creates actual crease boundaries. Interpolate original surface/texture
attributes before deformation; apply each region's normal transform while
retaining discontinuities between regions. Transfer the same field to skin,
artwork and inner lining. This reconstructs a stock-inspired crease layout for
different topology, not the donor's exact face connectivity or a fragment
simulation. No triangles were removed merely to manufacture visible holes.

Almost collinear authored vent faces exposed another failure: a nonlinear
field opened previously invisible slivers. Pin their feature edges and panel
perimeters. Verify conserved surface area before deformation, valid indices,
finite attributes, noncollapsed/nonreversed faces and unchanged intact chunks,
materials, frames and collision. Crease splitting increases stored geometry;
separate alternate-state totals from runtime rendering/performance claims.

The existing Python/NumPy/Pillow/DragonFF workflow plus SciPy performed asset
readback and culled comparisons of stock intact/damaged and target previous/new
panels. Two existing renderer clipping/depth regressions passed. No game launch,
impact-physics, fragment, performance or plugin compatibility test was performed.
Private implementation, assets and installation details remain withheld.

## Follow-up: evaluate crease strength against the reference

The owner found the triangular pass too subtle in the matched stock comparison.
Judge fold depth and sharpness beside the reference, not merely by whether the
target differs from its previous version. A stronger experiment added normal
buckling to existing crease geometry while retaining lateral fit, texture
coordinates, material chunks, intact components and collision. Narrow feature
edges stayed pinned; existing hard normals rotated with their faces. Culled
close-ups made the increased ridges and bumper crumpling directly comparable.

A normal-axis shear can rotate a valid face beyond 90 degrees. A negative dot
product with its previous normal alone does not prove topological inversion.
In this constrained pass, in-plane coordinates/projected winding remain exact;
face-area checks and exported readback separately reject collapse and invalid
attributes. Distinguish geometric validity from aesthetic acceptance and
gameplay evidence. The stronger pass retained the earlier crease topology,
passed static checks and the two renderer regressions, and was inspected in
matched CPU previews. No gameplay or plugin runtime test was performed.

## Follow-up: exposed engine detail after bonnet loss

On GTA:SA PC, removing a bonnet can expose an engine photograph stretched over
a shallow surface. An experiment replaced the central photograph with beveled
volumes for a longitudinal V6, separate cylinder banks, intake runners, plenum,
cover, intake duct, airbox and accessories. Retain the target vehicle's engine
identity while adopting stock vehicle texture/detail conventions. A stock
engine transplant is unnecessary. The
[Nissan 2003 press kit](https://usa.nissannews.com/en-US/releases/2003-350z-press-kit)
identifies the VQ35DE; the
[factory engine manual](https://boredmder.com/FSMs/Nissan/350z/2003/EM.pdf)
provides intake collector and duct context. These were consulted as mechanical
references; no vendor image was downloaded into the asset.

Reuse locally available atlas regions for the matching cover and cast surfaces,
shared vehicle metal and existing plastic/rubber textures for actual sides.
Check texture names case-insensitively against both local and shared dictionaries.
Preserve the original cowl/perimeter geometry and provide a recessed tray plus
lower backing: adding engine volumes alone does not close exposed gaps beneath
them. Compare culled oblique and top views, as a top view can hide missing sides.

The existing Python 3.11.8, NumPy 1.26.4, Pillow and local DragonFF workflow
generated the model, checked readback and produced matched CPU previews.
Existing materials, unrelated geometry, frame/atomic and collision chunks were
verified against the input; the texture dictionary and other archive payloads
were preserved. Two existing renderer regressions passed. New solid vertices
and face centroids were sampled against the closed bonnet underside. Such
sampling is not an exhaustive intersection proof; inherited perimeter junctions
must be distinguished from newly authored masses. No gameplay, deformation,
performance or plugin runtime test was performed. Implementation, assets and
private installation details remain withheld; the method is reproducible with
permitted local models/textures and a synthetic beveled-volume authoring exercise.

### Correction: retain context and align details to the atlas

Owner review rejected an empty surrounding bay, inconsistent material tones
and bolts placed on a guessed grid. Retain small wiring, brackets, fittings and
covered compartments as photographed surfaces when modeling each one is
unnecessary. Preserve original UVs and smooth normals on that context; suppress
the redundant central photograph beneath the replacement cover so it does not
look like a second lid. Locate raised fasteners by inverting the cover's actual
UV transform from measured native texel centres. Sample each cap at its mark,
and compare culled close-ups; a regular mechanical-looking grid is insufficient.

[GTA Scout](https://github.com/Dryxio/gta-scout) revision
`499ab20f625a90ef2ef3dc67bffc17589f522d59` (`gta-asset-search` 0.1.0a1)
was executed for its synthetic demo, fresh local source catalogue, shared-pack
matching, lexical discovery and native UV overlay. Shared descriptions had
limited matching coverage on the local installation; no semantic embeddings
were built. A junkyard engine texture lead was rejected rather than replacing
the target engine's identity. Metadata, UV context and visual evidence remain
distinct: successful catalogue construction does not validate the model.

Blender 4.5.3 initially crashed during the static importer's UV/color assignments.
A local review adapter creates both mesh attributes, then reacquires their
handles before writes. With that adaptation the Scout importer completed a
matched bay inspection scene; upstream files were unchanged. Record this
adaptation when reproducing rather than claiming the unmodified bridge passed.
Newly generated readback and two renderer regressions passed. Installation
remained guarded while GTA was running; no gameplay verification was performed.
Private implementation, asset identities and local evidence are withheld.

### Correction: a bound texture can still look untextured

Further owner inspection found flat caps, narrow side-strip mappings and an
overstretched backing patch. A valid texture binding is insufficient: constant
UVs sample one texel, while a tiny atlas strip stretched over a broad face can
lose readable detail. An auxiliary generated diffuse atlas with material-specific
metal, plastic, reservoir and mechanical-detail regions addressed those surfaces.
Map full cap/side extents into their material region; retain target-specific
cover branding and the existing photographic context separately. Do not credit
texture detail with independent geometry, component physics or runtime damage.

The finishing pass changes material assignments and UVs while preserving all
positions, normals, topology, original material chunks, unrelated geometry,
frames and collision. A native texture-dictionary append retains original
native texture chunks byte-for-byte and adds a D3D9 raster with full mip levels;
decoded pixels are checked against the authored input. Culled comparisons and
the adapted Scout/Blender inspection distinguish surface coverage from missing
textures. Generated atlas artwork and game assets remain private/local.

### Correction: match the visual frequency of the surrounding game

Owner review found the generated atlas more detailed than the desired GTA:SA
vehicle style. Simplifying the actual diffuse content matters as well as reducing
resolution: use broad material shading, modest wear and fewer fine surface marks.
The revised imagegen-authored atlas converts to a 256x256 native raster with four
128x128 material regions and full mipmaps. This experiment is an aesthetic
approximation, not evidence that all stock vehicles use that resolution.

The follow-up replaces only the previously added auxiliary native texture.
Dictionary count, every original vehicle native texture and the entire mapped
DFF remain unchanged. Native pixel readback and archive preservation checks
passed, as did the two existing renderer regressions. The adapted GTA Scout
importer and Blender 4.5.3 produced a revised inspection view with no missing
texture bindings. Source was committed before local installation; no gameplay
or performance test ran. Game assets, generated artwork, private implementation
and local paths remain withheld.

### Correction: use actual component geometry instead of blanket rounding

Owner review rejected rounding every procedural fitting. A trial was discarded
without installation: different castings, plastic covers and brackets need their
own silhouettes. Actual GTA Scout local searches found no VQ35 engine model;
the lexical engine result was a junkyard texture. A local car blend's embedded
engine material faces proved to be another coarse placeholder. Scout discovers
and inspects supplied GTA assets; it does not reconstruct engine geometry from
photographs or directly import STL scans.

[JustTheOtherDave's OEM VQ35DE intake scan](https://www.printables.com/model/1057081-oem-vq35de-intake-plenum-nissan-350z-infiniti-g35),
updated October 31, 2024, provides actual lid, lower-plenum and runner geometry
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The author's scan is explicitly incomplete rather than a watertight printable
mesh. Public STL download controls and Blender 4.5.3 were used; source files were
hashed, welded and reduced to roughly 2200/1400/1600 triangles for the experiment.
Attribution and ShareAlike remain applicable to distributed adapted geometry.

Keep discovery, authoring and inspection distinct: import/reduce the real scan
in Blender, fit its separate scanner poses to the target bay, convert it into the
existing DFF, then inspect through the adapted Scout bridge. Shading averages
adjoining scan normals within a crease threshold, without rounding every fitting.
No exact factory assembly dimensions are claimed. Remove obsolete procedural
duplicates and recess central photographic backing that otherwise hides the
imported geometry; preserve photographed wiring and the bay perimeter.

Native readback checks preserve unrelated geometry, material chunks, frames,
collision and the texture dictionary. Culled top/oblique and closed-bonnet views
were produced, along with sampled bonnet clearance and two passing renderer
regressions. The imported intake is partial, not a complete scanned engine.
Gameplay, exact mating dimensions and performance remain unverified. Private
implementation, adapted assets and local paths are withheld.

### Negative result: authentic scan geometry can still form a wrong assembly

Owner review rejected the fitted intake experiment after local installation.
Static import, material resolution and preservation checks passed, but the
separately scaled lower components and retained procedural cover/banks did not
form a coherent engine. Authentic source geometry is not proof of correct
assembly, and an inspection tool does not certify proportions or connections.

A subsequent preview uses factory manual EM-15/17 and
[the intake manufacturer's stock-bay photos](https://topspeedauto.com/content/CF-NISSAN-350Z-INTAKE.pdf)
to establish part relationships. Keep the upper scan uniformly scaled, omit
unregistered lower scan poses, reduce the plastic cover's depth, angle cylinder
banks and connect the throttle/duct/sensor chain. The visible throttle opening
must be identified at the neck's outer plane; nearby bolt-hole boundary points
can produce a plausible but wrong fitted circle. Inspect the resulting joint
visually, in addition to reporting plane/circle residuals.

Blender 4.5.3 and the same adapted Scout importer produced a static preview with
resolved texture bindings. Native readback retained unrelated model data and
sampled bonnet clearance passed. The follow-up remains a preview, not installed
or gameplay-tested. Component dimensions remain estimates rather than factory
measurements. Private authoring source, assets and paths remain withheld.

### Whole-compartment art direction and comparison correctness

Owner review also rejected the core-only revision: an engine placed inside a
photographed surrounding bay remained visually inconsistent. A complete
compartment treatment should coordinate silhouettes, structure, connections
and surface art across the inner wings, towers, rear covers, cowl, engine,
cooling system and harnesses. A readable component-specific diffuse atlas is
more useful than arbitrary generic surface patches. Small details may be
painted deliberately; major forms still need appropriate geometry.

Native UV-to-world measurements exposed misplaced towers in the earlier
authored layout. Reuse the supplied bay as placement/boundary evidence, rather
than assuming that a plausible guessed arrangement is correct. Photographic
geometry can contain disconnected raised islands: an edge appearing only once
is not necessarily an exterior boundary. Recess obsolete interior islands so
they cannot cover newly modeled components.

The follow-up uses a built-in-imagegen 4x4 diffuse atlas converted to 512x512
with full native mipmaps, plus newly authored compartment geometry. Actual
Scout/Blender 4.5.3 oblique, top and closed inspection ran; original model
attributes, unrelated geometry, frames, collision and original native texture
chunks were checked. Sampled bonnet probes cover vertices and face centroids,
not exhaustive intersections. The candidate remains uninstalled and has no
gameplay verification; dimensional fidelity and visual acceptance remain open.

Two comparison pitfalls were corrected. Before and after models need their
own matching texture dictionaries when an auxiliary atlas changes. Also hash
inputs before import and again after rendering: hashing only after a render
can incorrectly label an old loaded scene with a newly written file's hash.
Authoring and inspection must not mutate their shared inputs concurrently.
Generated art, game assets and private implementation remain withheld.

The next owner review identified overlapping geometry and rejected wholly new
texture artwork in favor of reuse. The duplicate cowl ledge and fully interior
photo islands were removed; the intake duct and outer harness were rerouted
around the tower instead of through it. Closed inspection also located a
headlamp backing protruding through the bumper, resolved by recessing it.
These are observed, scoped corrections, not an exhaustive intersection proof.

The revised atlas repacks existing vehicle engine-cover, plenum, compartment
and cap pixels with stock mechanical, plastic and metal regions. Record each
source texture, dictionary checksum and crop rectangle, and inspect the crops
at native resolution: a nominal metal or radiator rectangle can accidentally
include neighboring atlas parts. No generated artwork is used in this revised
candidate. Original native texture chunks remain unchanged; only the auxiliary
atlas is replaced. The asset remains a static review candidate, uninstalled.

A subsequent close-up isolated another construction error: a clamp on an
angled intake was a capped cylinder aligned to a world axis, rather than a
band around the hose. Its offset cap produced a cut-looking crescent beside
the sensor. Derive collar centers and tangents from the duct centerline, use
hollow annular bands, and insert matching duct sections around each band.
This scoped geometry correction keeps the reused texture pixels unchanged.
Static Scout views and sampled clearance checks do not establish gameplay
or exhaustive assembly intersection correctness.

### Stock rotating engine accessories

Stock San Andreas donor inspection through GTA Scout and Blender 4.5.3 found
separate pulley atomics in Bandito, BF Injection and Hotknife. BF Injection's
`misc_a` and `misc_e` each have 78 triangles, a local Y shaft axis and
`vehiclegeneric256` texture binding. Bandito's `misc_e` has 40 triangles and
uses its own interior texture; its frame orientation differs. Inspect the
local mesh, frame rotation and parent chain before reusing a pivot. These
are observed geometry facts, not proof of a travelling belt animation.

The [SilentPatch documentation](https://silentsblog.com/mods/gta-sa/) identifies
animated engine components on these three vehicles. Its
[vehicle implementation](https://github.com/CookiePLMonster/SilentPatch/blob/master/SilentPatchSA/VehicleSA.cpp)
gates the engine component speed using engine-on state and the time step.
Animation is vehicle runtime behavior, not a reusable DFF animation clip;
copying a pulley mesh alone does not establish animation on another model.

[VehFuncs spinning-part documentation](https://github.com/JuniorDjjr/VehFuncs/wiki/%5BEN%5D-Spinning-parts)
defines `f_gear` for engine-on rotation that speeds up with the gas pedal,
`mu=` for a speed multiplier, and default Y rotation with X/Z overrides.
A local authoring experiment reused the two BF Injection meshes as separate
chassis-child parts, retained native UV/material chunks, replaced procedural
accessories and fitted a tangential belt strap. Static readback checked the
original frame prefix, unrelated geometry, native bindings and sampled
bonnet clearance across full rotations. Offline demonstration rotation is
not a gameplay test: the belt remains stationary and the dependency is absent
in the inspected target. No game launch, plugin installation or asset install
was performed. Runtime compatibility and owner acceptance remain open.

Scout source revision was `499ab20f625a90ef2ef3dc67bffc17589f522d59`.
The stock catalog source pass needed an explicit `--ide data/vehicles.ide`;
the first metadata pass using only GTA.dat did not expose donor vehicle rows.
The corrected catalog search found Bandito as `sa:model:568`. Stock archive
extraction and exact texture decoding supplied the three actual Scout static
renders. Authoring and render-only section/motion work are supporting steps,
not claims that Scout authors animation. Native asset payloads, rendered
game-derived images and private implementation are withheld.

### Independent engine assembly motion

VehFuncs is one implementation option, not a requirement. A native module can
animate a small authored rig directly. Separate the rigid engine assembly
from fixed body equipment, parent its pulleys and belt to the engine pivot,
and keep each shaft's own pivot. Fixed reservoirs, strut brace and body panels
must not inherit engine vibration. External hose connections need allowance
for movement; the reviewed experiment uses sub-millimetre translation and
small rocking hidden inside their joint overlap, not a skinned hose system.

The inspected x86 SA executable has SHA-256
`48e05d75fee714c192cfbaff6b3e19f63fa7414fd74bd42a43178bc0dc052eb3`.
Disk readback found automobile vtable VA `0x871120`, virtual slot 17 pointing
to `0x6AAB50`; [Plugin-SDK's entity wrapper](https://github.com/DK22Pac/plugin-sdk/blob/master/plugin_sa/game_sa/CEntity.cpp)
also identifies PreRender as slot 17. RenderWare frame declarations and
vehicle offsets were cross-checked using local Plugin-SDK revision
`15f15b60bbf74c106e1b496ff92c98764abf4605`, attributed to the GTA Community.
Unknown target layouts and modified hook slots are refused. This disk/SDK
verification and compilation do not establish live ABI compatibility.

Useful motion checks cover frame-rate independence, engine-off stop/rest,
pause, bounded vibration and independent angle wrapping on shafts of unequal
radius. Multiplying an already wrapped crank angle by a non-integer pulley
ratio causes the accessory angle to jump at each revolution; integrate and
wrap each angle separately. Rebuild matrices from the rest pose rather than
adding vibration repeatedly. Reacquire frame pointers and distinguish reused
vehicles/clumps; advance simulation once per game frame, not each render pass.
Visual speed driven by the gas pedal is not a measurement of physical RPM.

The native module compiled with MSVC x86, C++17, warnings as errors, and host
motion checks passed. The authoring pass added coil/fuel wiring, heater and
vacuum/EVAP lines, power/ground cables and cooling/fan connections, reusing the
existing diffuse pixels. [Nissan's factory EM manual](https://boredmder.com/FSMs/Nissan/350z/2003/EM.pdf)
was consulted for system presence, not a claim of surveyed coordinates.
Actual Scout/Blender static and offline motion inspection is distinct from
native execution. No game launch or gameplay verification was performed.
Private rig implementation, game payloads and native binaries are withheld.

### Utility-pole alpha surfaces for fine vehicle wiring

Owner clarification selected San Andreas utility-pole wires as a low-geometry
reference. Actual Scout catalog searches `search telegraph --kind model --limit
6` and `search wires --limit 8` found `tlgraphpolegen` (model 1306,
`telegraph.txd`) and `cn_wires` (11625, `des_wires.txd`). A `search power --kind
model --limit 8` query returned no rows; a lexical miss does not establish asset
absence. Scout revision remained `499ab20f625a90ef2ef3dc67bffc17589f522d59`.

Local native inspection found `hangingwires2` on the pole: a 256x128 texture
with transparent background and several painted hanging strands. Sixteen
triangles use that material. `cn_wires` uses `telewires_law`, a 32x32 alpha
texture with parallel strands. These are native asset observations, rather
than a general assertion that every GTA wire uses the same representation.
Use independently permitted local inputs; no extracted assets are published.

An engine-bay authoring experiment reused both exact material and native raster
chunks, retaining alpha and mip levels with byte-identical readback. Fitted,
double-sided loop cards and bent ribbons depict multiple wires around existing
connectors in 240 triangles. Engine-side cards move with the engine; body-side
cards stay fixed. Heavy hoses retain solid geometry. System presence follows
the previously cited factory reference, while routing is artistic and does not
claim a complete or measured factory wiring reconstruction.

Connection review also corrected branches ending short of main looms, radiator
hoses missing their necks, and power/ground lines missing terminal geometry.
Derive branch endpoints from the actual main path and inspect the fitting;
nearby parts and passing bonnet checks alone do not prove a connection.
Actual adapted Scout/Blender 4.5.3 top, oblique and closed inspection resolved
all texture bindings. Native texture preservation, scoped tower/bonnet probes
and Python syntax checks passed. No game launch occurred. Alpha sorting,
runtime motion, damage and performance remain gameplay verification gates.
Private authoring source, model payloads and derived images remain withheld.

The follow-up motion review imports the exact installed model for full-bay and
closer accessory views. Twenty frames at 20 fps use the same idle rotation and
vibration constants as the compiled module, with no magnification of motion.
Independent frame prefixes prevent two camera sequences overwriting each
other. Record model identity and motion constants alongside the output; an
offline demonstration remains distinct from live animation verification.
Camera-ray face identification can help trace a screenshot crop, but does not
by itself establish connection or transparent-surface visibility.

### Connecting exposed engine-bay systems

The next experiment treats routing as a graph of named receiving terminals,
main bundles and branches. An experimental 74-connection plan covers cooling/heater,
fuel/EVAP, PCV/booster vacuum, ignition/injector/sensor wiring, power/grounds,
lighting/fans, washer, ABS/brake exits, steering and A/C. This is an artistic
system representation using locally permitted inputs, not an OEM pinout or
a reconstruction of every conductor and pipe throughout a vehicle.
[Nissan's CO manual](https://boredmder.com/FSMs/Nissan/350z/2003/CO.pdf) and the
previous EM reference were consulted for systems, not measured mesh placement.

The initial manually placed routes failed component-clearance checks: rear
compartment covers crowded the coils, injector connections were buried in
other engine parts, and a radiator connection entered a filled fan shroud.
More geometry alone did not fix connectivity. Fit terminals to exposed host
surfaces, reshape crowded equipment edges, replace duplicate service runs,
and give larger hoses explicit receiving necks. Preserve unrelated geometry,
damage frames and collision separately from intentional service changes.

Supporting construction used NumPy and SciPy 1.15.3 spatial queries, separate
from the executed Scout importer. A signed-distance grid with 12.5mm spacing
plans corridors around authored surfaces, retained body surfaces, the closed
bonnet, belt and full-turn shaft envelopes. Reserve previous routes and allow
relative engine/body motion. Grid endpoints and diagonal moves require checks;
an earlier grid-only pass still crossed a fan hub and firewall. Sampled triangle
clearance and finite segment-to-segment checks are subsequent verification,
not substitutes for inspecting actual rendered pixels. Named shared terminals
permit local branch joins; unrelated crossing runs need separate clearance.

Texture reuse keeps the native diffuse and alpha raster chunks unchanged;
coloured power identification can use material modulation. Fine wiring uses
double-sided native alpha ribbons and heavy plumbing keeps solid silhouettes.
Offline motion uses the same constants as the native module, without enlarged
vibration. Full factory completeness, every-angle visibility, alpha sorting,
live animation, damage and frame-time behaviour remain distinct gates.
Private construction source, model payloads and derived images are withheld.

Follow-up on 2026-10-03: full routing clearance was not achieved. Greedy ordering
and choosing only the nearest free terminal cell can leave an otherwise locally
clear endpoint without a complete corridor. Trying multiple terminal links is
useful, but did not complete this crowded experimental plan. Do not report it as
an intersection-free factory reconstruction.

The owner explicitly accepted an earlier exported artistic draft after seeing
its actual Scout top/oblique images and its stated limitations. A frozen
authoring graph reproduced the same model SHA-256 byte-for-byte; it contains
no binary model or texture payload. Expanded reinspection retained 25 component
and 28 route-pair findings. Record this as an accepted preview installation,
not a passed routing audit. An exact preview-identity exception can retain
failed results while limiting approval to the model that was actually shown.

The owner also requested 50% larger idle vibration. Both native and offline
inspection constants were changed together, leaving frequencies and shaft
speed unchanged. MSVC x86 warnings-as-errors compilation and meaningful motion
tests passed. Eight conservative extreme poses over 11,044 active engine
vertices produced maximum displacement 2.871mm and minimum sampled closed-bonnet
gap 14.362mm. These finite bonnet checks do not resolve the routing findings.
Actual Scout/Blender 4.5.3 full and close motion views resolved their textures;
the resulting 20-frame, 20-fps previews use the same new idle constants without
extra demonstration magnification. Gameplay execution remains unverified.

## GTA III windscreen debris and SA starter timing, 2026-12-26

Why can a windscreen crack and disappear without any glass fragments?
In a classic PC GTA III test, Kuruma model 111 had a visible windscreen
and **zero** collision triangles marked as glass. The car glass routine
needed two such triangles to construct a pane. The panel state reached
missing even when the routine could not construct it.

To reproduce, use a locally supplied stock car. Count glass surfaces in
its active collision model. With a fixed front three-quarter camera,
trace the same frontal ray twice and log both the world hit and panel
status. Inspect consecutive frames beginning just before the second hit.
In the test, the status advanced from 0 to 1 to 3. Measuring the visible
windscreen in vehicle space before hiding it gave an immediate burst
over the bonnet. The ordinary car highlight pass kept the shards
translucent. Adding the cracked surface pass made them look opaque.
Also test the near and far doors separately, an intact second car and
a repair. A translucent material can cover several panes on custom cars.

The instrumented Windows x64 build combined Hezkore re3 `4b900740`
and x87 GTA Extended `f8142f1a`. Its SHA-256 was
`ac6820729189c6a153d2674ea2fc4eb7fa2d0df33272c1618f275afeb3918c35`.
An isolated D3D9 through DXVK capture at 24 fps showed two independent
left panes, the frontal transition and repair. Rays were scripted.
The capture does not establish manual weapon aiming or every model.

For a separate starter comparison, the local settings for
[Izzy's Lively Vehicle Physics](https://www.nexusmods.com/gtasanandreas/mods/3195)
identified version 2.0. The x86 SA plugin SHA-256 was
`8a3e5bdcb68a6b017df24d21a45df1b8676780cd5e5455032be990ce552bdb28`.
Use a permitted local input with Ghidra 12.1.3, PyGhidra 3.1 and JDK 25.
The headless import used `-analysisTimeoutPerFile 3600 -max-cpu 4` and
`-postScript ExportDecompiled.py <local-output>` with the Workshop
[exporter](../tooling/source/workshop/deploy/ghidra_scripts/ExportDecompiled.py)
at SHA-256 `f47ae51a30c91880bd9e0843e76595ec68b2b96b19a587f75497fdd6f3c4478c`.
All 1,021 function entries had assembly and pseudocode. Check floating
point order against the instructions. The ordinary starter path appears
to apply a fixed engagement time after limiting a randomized,
health-dependent crank interval. An isolated III adaptation sampled
engine-on at 867 ms at health 1,000 and 2,631 ms at health 460.
These are individual III trials. The SA binary was only inspected
statically. CLEO analysis did not apply to a native plugin. Game data,
decompiler output, integration code and captures remain local.

### Checking moving panels and regional damage in III

The same upstream pair was tested on Windows x64 with D3D9 through
DXVK on an isolated desktop. A settings comparison against the same
SA 2.0 input found 34 non-motorcycle defaults plus a model class
section. Matching the settings alone cannot establish gameplay parity.
Use three separate checks with a locally supplied stock Kuruma.

1. Trace identical 10-point shots through the weapon line-of-sight
   routine. Pass the returned world contact to vehicle damage. Some
   call sites omit this argument, leaving the default zero vector and
   losing the hit region. The test applied 13 points at the front
   and 7 at a rear quarter at 130% and 70% respectively. The second
   of two higher frontal rays removed the windshield. This diagnostic
   explicitly invoked damage after the trace. It did not test every
   weapon's trigger path. Build SHA-256 was
   `996afbeb9b7a5efc0f622d4c0389e699f01a45f3c916f9da1216d0e4a8bdd842`.
2. Put a small sphere at the outer part of an open door and close the
   door without moving the target. In the native collision routine,
   each model's spheres are tested against the other model's bounds.
   Initializing only the moving panel's bounding sphere yielded zero
   contacts in both positions. With its box initialized too, the same
   test produced four contacts open and zero closed.
3. Log throttle, hinge angle and the rolling close animation separately.
   A free hinge can swing shut before the timed close ever starts.
   In the corrected trial the timer crossed one second at 1,033 ms.
   For a blocked exit, check body placement throughout the transition.
   A side crawl carried the driver outside the door before the climb.
   A forward rise with a landing height sampled on the bonnet kept the
   exit over the windscreen. The test forced both door-clearance checks
   to fail. It does not establish detection in every parking space.

Trials 2 and 3 used scripted inputs and the same instrumented build,
SHA-256 `33371b1edbd0d665c268cda64a28eb115fcf582aa325268c5f459cfbcdcd9f4e`.
These observations concern a III adaptation. They establish neither
SA runtime measurements nor multiplayer behavior.

### Keeping a punctured tyre in contact with the road in III

Tested the same III upstream pair on Windows x64, D3D9 through DXVK
3.1.1. In a local diagnostic, hold a side camera on a stock Kuruma
at 24 fps. Accelerate, trigger a left front puncture at 2.81 s, brake
at 5.45 s and repair at 7.72 s. Compare the hub against the recorded
road contact in the car's local vertical axis. Use the same input
sequence and check the wheel across several rotations.

- Scaling the wheel vertically made the rim oval. The measured wheel
  used a nominal radius of 0.35 world units and its mesh had 135 vertices.
  The wheel render callback selects the distance variant again after
  the wheel has been posed. Deform a private copy of that variant at
  draw time. Transform the road normal into wheel space and compress
  only the outer rubber below the axle. Start from the original vertices
  each frame and restore the shared variant immediately after drawing.
- Check both grip and particle ownership. In the first run two loss
  factors multiplied and two emitters ran on the same wheel. The stock
  emitter started before deflation and the resulting spray crossed the
  door. With one emitter, require a loaded spring on a hard surface.
  The contact timer alone can remain positive after a wheel lifts.
  Project the current hub onto the contact plane, constrain launch
  velocity after the particle profile adds its random spread, and vary
  the burst rate with elapsed simulation time and tangential speed.
- Median local hub height in the revised trial was 0.351 before the
  puncture, 0.254 while flat and 0.354 after repair. Sample windows were
  1.20–2.66, 4.25–5.00 and 8.20–9.00 seconds. The original flat trial
  measured 0.230. Disabling sparks suppressed rim spray in the sampled
  frames while leaving the flat wheel visible. Custom wheel radii,
  materials and airborne transitions need separate checks.

Diagnostic SHA-256 values were
`8597f1ce613db180851aa987c5c72c317225e4d176385954cb8c843021f0ad44`
before and
`fc5737c6373bbd22cd7f03ba2ff3903b6b9747c3c39ed605aab11fac6d3f7650`
after. The test invoked the native tyre event directly. Assets,
instrumentation and captures remain local.

## Drive axles, wheel faces and voice lifetime, 2026-12-26

Further local Windows x64 checks used the same re3 and GTA Extended
revisions above, an unswitched desktop and D3D9 through DXVK. These
are scripted gameplay tests. Keep the vehicle assets and audio local.

- Read the live transmission field. In the automobile wheel array the
  order is left front, left rear, right front, right rear. From a stop,
  release the handbrake and press both pedals together. Sample spinning
  wheels as a four-bit mask, bit zero first. Expect 5 for front drive
  (Manana), 10 for rear drive (Banshee), 15 for four-wheel drive
  (Patriot and Stinger). Record ground contact, signed wheel rates,
  chassis speed and pedal release as well. Smoke alone can hide a wheel.
- A braked wheel can lose all thrust before slip classification. A
  separate differential limiter can also reduce thrust to zero when
  a standing burnout has already released adhesion. Decide both axles
  before the first wheel, and keep ordinary launch slip separate.
  On a slope, releasing every axle let the four-wheel car roll beyond
  the entry threshold within 0.25 seconds. A bounded brake force along
  the chassis kept all four spinning in 29 samples over 2.3 seconds on
  each of the two test vehicles. The six front, rear and four-wheel
  runs across two control paths each returned to zero spinning wheels.
- Measure the selected LOD in wheel space. One custom 244-vertex
  wheel had tread at radius 0.50 and four corners of a textured face
  at radius 0.61. Exclude the oversized face from contact deformation.
  The tandem truck used a single rear damage index for two visual
  wheels on each side. Check spark origins at both longitudinal
  positions and keep one emission budget for the pair.
- A queued sound event can still reference an empty optional sample.
  Verify descriptor size, frequency, channel start, gain and captured
  signal independently. For a held starter, sustain the motor and
  compression until the actual ignition event. Exercise failure, a
  fresh pedal press, cutout, a dead-engine click and cancellation.
  OpenAL Soft wave output with streams suppressed confirmed those
  events, the tyre pop, rolling loop, scrape and an injected bump.

Diagnostic SHA-256 values were
`32079fb21c5556077438d5c637fbd882aeb830647b6a74b75b344f4777a1ba1d`
for the standing start,
`8a3e0a4de82cad97d5ff5f7ed3e3bfbd7e8131c033a00ad7115af928ae754f34`
for the slope correction and
`1a1e9c9a4b255fd20eae9eed046565ff68e371ce7ee587beeb3e8fa72f3c46fc`
for audio capture. The ignition tests exercised a local adaptation.
They do not establish matching waveforms or exact SA failure thresholds.

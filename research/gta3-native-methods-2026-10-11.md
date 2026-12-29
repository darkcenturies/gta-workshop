# GTA III development methods and public findings — 2026-10-11

## Question, target and evidence boundary

Which lessons from source-integrated GTA III development can become reproducible
public tools without distributing game inputs or runtime implementations?
This return covers source, formats, menus, assets, worlds, saves, rendering,
population, timing, recordings and publication. It supplements existing
[character-rig](re3-sa-character-rigs-2026-10-04.md),
[renderer](re3-distant-coronas-2026-10-04.md),
[loader](re3-modloader-callbacks-2026-10-04.md),
[script-assertion](gta3-pager-extension-2026-10-03.md) and
[historical restoration](gta3-darkel-reconstruction-2026-10-03.md) findings.

Source reviewed: public gta3-faithful revision
[`ed918ec17d37149bb639d272846cd35dc191ea7e`](https://github.com/darkcenturies/gta3-faithful/commit/ed918ec17d37149bb639d272846cd35dc191ea7e).
Its source integration pins Extended engine
`f8142f1a7cefcfd6bcd778ed8802e21c93b97c91`.
Descriptions of prior native/installation checks below come from committed
developer records, not a new game run in this contribution. The nine new
[standalone tools](../docs/VALKYRIE-DEVELOPMENT-TOOLS.md) execute offline analysis
and synthetic checks. Their reports always distinguish that from gameplay.
The [searchable record set](gta3-public-findings.json) uses `inspected` for this
source/documentation review and preserves separate limitations for each subject.

The required [Dryxio routes](dryxio-catalog.md) were consulted for scripting,
engine, graphics and authoring applicability. CLEO AI was not executed: these
commands analyze supplied SCM/schema or measured records rather than authoring
a CLEO source program. No new adoption or execution of those external tools is
claimed. Original upstream notices and the existing evidence ledger are retained.

## Scripts, worlds and restoration

1. **SCM format must match the interpreter.** GTA III tagged float literals use
   signed 16-bit fixed point divided by 16. Debug declarations can omit variable
   argument tails or differ at particular opcodes. Decoding must bound every
   section/argument and validate branches against actual instruction starts.
   A text search, a decoded name or a retained engine function does not establish
   a surviving character mission. See the pinned
   [SCM helper](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/tools/scm_gta3.py)
   and the existing assertion finding. `valkyrie-scripts` requires a supplied
   exact-target schema and does not bundle the interpreter or extracted scripts.

2. **An optional conversion is a separate world contract.** World files should
   stay outside paths where a disabled world could activate through ordinary
   mod loading. Validate referenced files, retain the complete supplied script,
   freeze selection before streaming, and fall back when the pack is incomplete.
   The pinned [Upstate records](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/docs/UPSTATE.md)
   describe hash verification and separate save profiles; they explicitly leave
   full gameplay verification with the owner.

3. **Expanded capacities do not imply stock save compatibility.** Static runtime
   capacities, serialized stock lengths and an optional world's block lengths
   are separate contracts. Validate length/profile before calling native loaders
   and retain stock cull/cache shapes when stock mode is selected. Historical
   retail conversion saves are not automatically valid for the source host.
   `valkyrie-saves` validates supplied bounds/lengths; it does not discover them.

4. **Texture/name/ID resolution requires its own audit.** The
   [campaign adaptation](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/docs/GTA3D-CAMPAIGN.md)
   records displayed model names disagreeing with actual IDs and special actor
   geometry needing its matching texture dictionary. Some old DFFs contain valid
   trailing data outside inaccurate outer sizes; blindly trimming at that size
   can lose required content. Preserve original inputs and audit format context.

5. **Radar artwork has a measurable round-trip contract.** The locally supplied
   world's 28 radar overrides are combined with 64 base tiles, retaining the
   declared world bounds, then composed into nine pause-map textures. Decoding
   the produced native TXD must reproduce the intended pixels. Successful map
   generation does not prove world alignment or navigation in gameplay.

6. **Recovery and authorship remain different categories.** The historical
   catalogue documents retained assets, disabled code, platform differences,
   existing upstream features, proposals and reconstruction separately. Camera
   pickups/mines retain mechanics, but chosen world placement is authored.
   Busker models can survive while performances, audio and tipping rules are
   authored. No authentic missing Darkel missions or dialogue were recovered.
   Existing [world-cleanup findings](gta3-darkel-reconstruction-2026-10-03.md)
   also require removing owned objects before object-pool serialization and
   preserving unrelated script pickups. Preflight available slots before native
   allocators can evict unrelated pickups.

## Timing, populations and visibility

7. **Measure actual routines over equal elapsed time.** The pinned
   [native timing records](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/docs/SOURCE-INTEGRATION.md)
   describe 30/60/165/240 FPS fixtures and disabled-control reproduction of the
   original differences. Held-walk acceleration and damping require one affine
   composition; changing damping alone changes steady speed. Fractional vibration
   milliseconds must survive integer countdowns. Flames, smoke and cached flicker
   need a shared reference emission clock. Helicopter/aircraft statements and
   collision/damage need routine-specific checks, not blanket physics claims.
   `valkyrie-timing` analyzes supplied traces; sparse samples can hide short events.

8. **Native regression drivers need owned, isolated fixtures.** Testing hooks,
   temporary state and captures stay outside production packages. Source-site
   checks should stop when a pinned statement/site count changes rather than
   silently applying a patch to a different revision. Compilation, formula tests,
   controlled engine runs and complete gameplay answer different questions.

9. **Walkers and drivers compete for a shared pool.** The
   [population correction](https://github.com/darkcenturies/gta3-faithful/commit/0a846fca77943e849459d7a6afb4815a2cd39093)
   records extended walkers exhausting driver reserve with spare vehicle slots.
   Increasing that target's ped capacity from 140 to 256 retains replay's uint8
   index range; it does not create unlimited capacity or increase every quota.
   Source records report greater distant counts in one controlled sample. They
   do not promise equal nearby counts or frame-time cost everywhere.

10. **Spawn, retention, density and detail are independent controls.** Native
    nearby attempts/quotas should survive while distant attempts get their own
    budget and scaled acceptance gates. Distant vehicles must not satisfy local
    traffic quotas or block emergency dispatch. A successful spawn, a screen
    projection and an atomic submission do not establish visible pixels: buildings
    can occlude them. Use native counts and captures together. See
    [distance controls](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/docs/DISTANCE-CONTROLS.md).

### How often does a passing driver see a street encounter?

Count one approach per visit, even if the driver waits at the corner for
hundreds of frames. Define the exit boundary and the conditions for another
visit before recording. Log all visits, eligible visits, selections, successful
starts and cues visible or audible from the ordinary driving view. Keep forced
starts separate. For example, if eight of ten approaches qualify, four scenes
are selected, three start and two can be seen, the player sees two in ten.
Raising the selection chance alone would leave the failed start and the
missed sightline unexplained. These counts illustrate the method.

Repeat the route without intervening. Check that the scene ends by itself,
then compare stopping to help, leaving with a vehicle and starting a mission
midway. Check traffic and actor counts after each exit. Track who now controls
the vehicle before interpreting a remaining car as a cleanup failure.

A synthetic GTA III capacity check with Workshop `cd25766` and Python 3.11.8
used this `pass.csv` input with the [population tool](../docs/VALKYRIE-DEVELOPMENT-TOOLS.md#valkyrie-population).

```csv
scenario,time_s,walkers,occupants,vehicles,near_vehicles,far_vehicles,near_walkers,far_walkers
pass,0,9,6,6,6,0,9,0
pass,1,11,7,7,7,0,11,0
pass,2,9,6,6,6,0,9,0
```

```powershell
python -B valkyrie.py run valkyrie-population -- pass.csv --ped-capacity 20 --vehicle-capacity 12 --ped-reserve 2
```

Only the middle sample reached the two-slot pedestrian reserve, with five
vehicle slots still free. Sampling just the endpoints would miss it. These
are invented capacities. The check measures neither spawn failures nor
encounter frequency in a game. No game ran. Private integration details
and game inputs are excluded.

### Which encounters belong in a neighbourhood?

In a classic GTA III PC sample, two different neighbourhood names used the
same pair of pedestrian groups. Both groups included a criminal, but the
model changed at night. Another neighbourhood included one only at night.
Using a group comment as a unique map label would miss that distinction.

To check a permitted copy, compare the zone group command in the main
script with the zone definitions, translated place names, pedestrian groups
and model types. Follow the type through population selection to the civilian
decision that can start a mugging or vehicle theft. A model's personality
statistic alone does not establish its type. In particular, check whether a
police reaction comes from an optional port before attributing it to retail.

The offline check used a bounded Python 3.11 scan for opcode `0324` (hex),
an eight-byte label and two tagged byte literals. Read the label up to its
first zero even when later bytes are nonzero. The scan found 43 candidate
day and night pairs including the engine's root zone. Check zone type
before counting an assignment as effective. The script SHA-256 was
`e4f809e770418842565c86d133edf88f42c85d61a4825d1322cd70c584d17e96`.
The comparison used Hezkore's re3 `5f84f8d` and x87's GTA Extended
`f8142f1`, including the group setter, clock and pedestrian routines.
This was a pattern check, not a full script decode or a trace of execution.
Neither group membership nor shared reconstruction code establishes retail
frequency. Record active overrides and compare ordinary visits across the
time boundary before changing spawn rates. Game data and private integration
details stay with their owners.

### Separate a street incident from the reactions it causes

A GTA III PC reconstruction on Windows x64, D3D9 through DXVK 3.1.1,
showed a street mugging during the opening mission. On foot near the
Portland end of the bridge, the player did not initiate the incident.
The attacker selected a civilian, acquired the successful mugging flag
and fled. The victim fought back. Both targeted each other during the
fight. After the victim died, six distinct pedestrians investigated a
dead pedestrian. Four were within two horizontal game units of the body
in the same sample. Counting objectives as arrivals would overstate the
crowd. The camera did not show every participant.

To repeat the observation with a permitted build and matching symbols,
record mission state, game clock, actor slot and generation, creation
type, position, objective, target, action and investigation type on
each sample. Count an investigation type only while the actor is in the
investigation state. Old values can persist after the action ends.
Use generation changes to exclude reused slots. Check both ends of a
fight and distinguish a successful mugging flag from a money pickup.

In a separate controlled stimulus in the same session, the built-in
vehicle explosion cheat produced a sample with five ambient pedestrians
fleeing a position and eight investigating explosions. This does not
measure natural explosion frequency. In the x87 `f8142f1` source,
compare vehicle and position-only events in `Explosion.cpp` with
`CheckForExplosions` and the distance checks in `CivilianPed.cpp`.
A collision alone did not establish a crowd trigger. For dispatch,
compare `Accident.cpp` victim records and `Fire.cpp` reported fires
with the separate checks in `CarCtrl.cpp`. Counting crashed vehicles
cannot predict when a new emergency vehicle will arrive.

The run used a separate unswitched desktop, redirected profile and
read-only sampling at roughly 0.15-second intervals. An unavailable
optional vehicle modification was omitted from the test profile.
This was one mission session, without a retail comparison or a
free-roam frequency test. Private symbols, player identity, traces,
recordings and implementation are withheld.

### Verify the trigger before calling a behaviour a backport

For GTA III PC, trace the selection, reaction and exit separately. Review
of [dpteam/reSA, San Andreas 1.0 US](https://github.com/dpteam/reSA/tree/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329),
a fork of [gta-reversed](https://github.com/gta-reversed/gta-reversed),
found three useful distinctions.

- [Vehicle damage](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/Events/EventHandler.cpp#L2508-L2548)
  can select [road rage](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/Tasks/TaskTypes/TaskComplexRoadRage.cpp#L85-L167).
  Check leaving the car, facing the target, gesturing and returning to traffic.
  In one PC San Andreas installation, the collision row (event 73) in
  `data/decision/Allowed` includes [road rage task 1031](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/Enums/eTaskType.h#L427)
  in `R_Norm.ped` and `R_Tough.ped`, absent from `R_Weak.ped`. Read two
  header fields then [13 fields per choice](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/DecisionMakers/DecisionMakerTypesFileLoader.cpp#L99-L132).
  Selection weights alone cannot establish encounter frequency. Check
  profile assignment and gesture compatibility in gameplay.
- [Patrol scanning](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/Tasks/TaskTypes/TaskComplexWanderCop.cpp#L168-L217)
  tests range, facing, visibility and activity before sending paired chase
  and flee events. It does not require witnessing a particular theft.
  Compare the existing Vice City option in x87 `f8142f1`, `CopPed.cpp`,
  before installing another pursuit routine.
- [Escape by any means](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/Tasks/TaskTypes/TaskComplexFleeAnyMeans.cpp#L150-L214)
  checks separation from the threat and a nearby vehicle ahead. The
  [theft task](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/Tasks/TaskTypes/TaskComplexStealCar.cpp#L73-L135)
  handles entry, timeout and driving away. The
  [wandering criminal scan](https://github.com/dpteam/reSA/blob/5f1419b99844a0bb3d5c1fcc490a201b6a6a9329/source/game_sa/Tasks/TaskTypes/TaskComplexWanderCriminal.cpp#L9-L42)
  still calls the original executable. A mugging-specific trigger would
  require its own evidence or explicit attribution as an adaptation.

Reproduce the source review by following the linked handlers into each task,
including failed entry and lost targets. No San Andreas executable, new port
or comparative gameplay trial was run for this review. The preceding GTA III
observations are baseline evidence only. Private integration details stay local.

## Rigs, menus, graphics and platforms

11. **Vehicle poses are more than a readable IFP.** Actual bind rigs, SA animation
    Root, III quaternion conventions, seated origins and unchanged target masks
    matter. Sparse actions inherit missing base tracks. A partial waist can
    suppress the base translation: the vehicle-specific left drive-by needed an
    explicit translated waist track. Seat shifts are quantized at 1/128 m and
    should persist through action blending. The existing
    [vehicle-pose return](../docs/VALKYRIE-TOOLING.md#valkyrie-animation)
    includes loader/rig checks; wheel contact, NPC fit and entry/exit still need
    gameplay review. A common offset is not per-vehicle fitting.

12. **Contact metrics can conceal unsuitable visible shapes.** Previous character
    checks found matching palm centres despite an open detonator hand. Grip shape,
    source deformation, compactness, camera orientation and actual close-ups need
    independent checks. Existing rig findings also document MSAA corrupting an
    isolated offscreen depth pair: inspect stock geometry and render state before
    blaming conversion. Preserve these useful negative outcomes.

13. **Settings tests must exercise the correct layer.** Missing/new keys should
    receive declared defaults without replacing valid old OFF choices. Native
    streaming and auxiliary indices must latch the same optional-asset selection
    against the same absolute game root. Restore Defaults affects its own page;
    resolution/screen mode/MSAA require a valid device-recreation phase. Key labels,
    scrolling, layout scaling and settings persistence require their own checks.
    [Display/Graphics records](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/docs/DISPLAY-GRAPHICS.md)
    describe those checks. `valkyrie-settings` covers supplied INIs, not native UI.

14. **Graphics comparisons require matching actual pipelines and inputs.** Source
    now exposes MatFX/Neo/Spec/Env vehicle selections. Lighting records distinguish
    coronas, point lights, vehicle reflections, world ambient, dynamic-object
    ambient, filter and weather interpolation. A menu value or executable name
    does not prove a GPU contribution. Driver AO must be isolated independently.
    Compare loaded texture/effect values, render state and matched captures.
    [Alpha lighting](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/docs/ALPHA-LIGHTING.md)
    describes authored calibration, not recovered original alpha parameters.

15. **Silhouette shadows have budgets and fallbacks.** The recorded native renderer
    projects animated geometry onto collision surfaces, uses a bounded mask cache
    and limits refresh frequency independently of display FPS. Missing geometry,
    allocation or upload can fall back to stock projections. Ground projection
    does not imply building-wall shadow maps, and extending range cannot create
    shadows for unloaded objects. Pipeline selection, shadow mode and driver AO
    remain separate operations.

16. **Screenshot reconstruction is measured adaptation.** HUD positions and ink
    bounds can be measured against an exact-resolution reference; a different
    image resolution invalidates those gates. Retained stock artwork, a fan
    reconstruction font, authored armour treatment and user-selected punctuation
    must retain their own provenance. Pixel similarity cannot authenticate unseen
    behaviour, typography, map artwork or missing original code.

17. **Platform fixes have platform-specific proof.** The
    [Mac records](https://github.com/darkcenturies/gta3-faithful/blob/ed918ec17d37149bb639d272846cd35dc191ea7e/docs/MAC-FINDINGS.md)
    distinguish Retina pixels from Cocoa points, initial framebuffer size,
    focus/cursor release, native fullscreen and render-resource shutdown order.
    Headless MSAA can be explicitly skipped when no context is available; a
    present context with a failed sample count remains a failure. Build/architecture
    checks do not establish every platform's gameplay. Dummy textures with empty
    rasters need dimension validation before accepting them as station artwork.

## Recordings, diagnostics and publishing

18. **Record against simulation time and keep provenance.** Committed chase/Dodo
    records use a fixed 30 FPS testing clock and 48 kHz OpenAL loopback so capture
    overhead cannot change motion or recorded duration. Native contacts/events
    are measured separately from authored routes/camera cuts and triggered
    explosions. A building-contact gate before a scripted explosion is not an
    unassisted flight or historical footage. Non-silent audio, event frames and
    stream metadata are distinct gates. `valkyrie-capture` audits supplied frames
    and PCM; it cannot independently prove event or audio origin.

19. **Diagnostics need matching identities and explicit extents.** Resolve loaded
    VA to RVA against the exact image base, image bounds and target hash. An
    address beyond a supplied symbol's range stays unresolved; nearest-name
    guessing is not proof. Compiler-derived interfaces, SDK layout comparisons
    and COFF extraction are useful future work but the unfinished project-specific
    module/host generators are not exported in this update. No live dump or
    private stack is a public example.

20. **Publication and installation need separate integrity contracts.** Verify
    source revision, dependency pins, architecture, allowlisted package scope and
    each payload hash. A recognized upgrade may replace only known identities;
    unknown binaries, unrelated ASIs, settings, saves and original archives need
    preservation or explicit compatibility investigation. Rechecking output
    hashes does not substitute for runtime tests. Public tool demos use original
    fixtures; shipping source hosts and game-derived packs follows their own rules.

## Public reproduction, withholding and completed checks

### Opening props and restart lifetime checks, 2026-10-12

In a source-integrated GTA III Windows x64 D3D9 target, the opening bridge
wrecks were static props with authored grey/teal material RGB. Their original
model bytes and decoded texture colours matched the locally supplied reference.
The Neo world callback forced material RGB to white, including untextured paint.
Honouring geometry modulation restored the colours in native captures. Inspect
the object's actual model/render path before changing a vehicle colour palette
or replacing textures. A vehicle-looking prop can use the world pipeline.

The same target reproduced `0xc0000374` heap corruption during the second
New Game restart. Matching symbols placed the detected failure in vehicle
MatFX texture/raster destruction. Detection during a free does not by itself
identify the earlier lifetime error. Source-order review found that level
loading could bind vehicle materials before new reflection textures loaded,
while shutdown retained the previous texture pointers. Loading those resources
before models and clearing released pointers passed six opening sequences,
five actual shutdown/reinitialisation cycles, twelve world-renderer on/off
captures and clean process exit. The tested repair moves from version 0.2.134
to 0.2.135; OpenGL has source-level integration checks only.

Use `valkyrie-rendering` to compare captures with explicit camera, scene,
renderer, revision and simulation-time metadata; declare the renderer/revision
changes you intend to compare. Its pixel report cannot determine whether paint
is correct. Use `valkyrie-diagnostics` only with independently supplied exact
image identities and symbol ranges. It does not decode PDBs or minidumps; those
were evaluated separately with a native debugger. A small dump can omit the
texture object, so do not invent its fields or infer an owning texture from a
nearest symbol. Repeat resource teardown as well as cold startup.

This return publishes the reusable methods and observed validation counts.
Game-derived props, textures, captures, private dumps, addresses, configuration,
symbols and runtime implementation remain withheld. It establishes the sampled
opening/restart repair, not every mission, renderer, vehicle or GPU combination.

### Radio-off artwork legibility, 2026-10-12

A small radio-off pictogram used more shading and detail than neighbouring
station logos, and its crossed-out device did not communicate the state clearly.
An authored 32-pixel, two-colour `RADIO OFF` wordmark makes the state explicit.
Judge both meaning and visual detail beside the real neighbouring icons at the
rendered size; a large nearest-neighbour preview only establishes the pixel design.
Keep one authored input for the packed texture and native fallback so an active
fallback cannot silently restore older artwork. Check which source the game
actually draws before editing an external texture dictionary.

Windows x64 D3D9 checks for source target 0.2.136 passed seventeen HUD stages
at each of 1280×720 and 640×480, including nine stations, radio off, wanted
levels 0–6 and HUD restart. Actual captured off-state pixels, centering and
clearance passed; manual review compared the wordmark with all nine rendered
station logos. This establishes the sampled HUD presentation, not every
language, UI scaling mode, renderer or subjective style preference.

Use `valkyrie-rendering` for controlled capture comparisons and
`valkyrie-restoration` for the evidence catalogue. Pixel differences and texture
resolution alone cannot establish legibility or stylistic fit. Native game
captures and neighbouring game-derived logos remain private.

### Radio-off stylistic fit and effective sampling, 2026-10-12

Legibility and stylistic fit are separate checks. The earlier two-colour
wordmark made the state clear, but its rigid square glyphs and saturated flat
blue still stood out beside shaded station logos. A subsequent authored
32-pixel wordmark uses condensed slanted outlines, muted steel-blue shading
and soft alpha edges. Keep the native fallback and packed texture byte-identical;
otherwise changing a dictionary can leave the active fallback unchanged.

Inspect the actual sprite draw path before attributing sharpness to a texture's
filter metadata. In the pinned re3 Extended f8142f1 path, sprite setup binds the
raster without applying the texture's filter. Native capture instrumentation
confirmed the same effective nearest sampling for all nine station icons and
off; the difference came from the artwork rather than a special off-state
sampling mode. Applying extra filtering only to the new icon would introduce
another difference instead of addressing the source artwork.

Candidate 0.2.142 passed seventeen native HUD stages at each of 1280×720 and
640×480: all nine stations, off, wanted levels 0–6, clearance and HUD restart.
Captured letter interiors matched the authored texture with mean RGB channel
error below 0.01 on the 0–255 scale. Manual review compared actual-size icon
strips at both resolutions. This establishes the sampled presentation and
common sampling, not universal aesthetic agreement or historical authenticity.

`valkyrie-rendering` (source SHA-256
`2156dc9af06dd2a5ba1687325da891d4c5ce9ed5a9e8818deb1f82d44136b437`)
was executed on the two original authored 32×32 transparent images with
identical offline renderer, canvas and static-time metadata, allowing only
the declared target revision to differ. Reproduce with independently authored
inputs using `python valkyrie.py run valkyrie-rendering -- before.png after.png
--reference-meta before.json --candidate-meta after.json --allow-condition
target_revision`. It measures pixel changes and does not judge visual fit or
perform the native HUD checks. The native checks used separate private
instrumentation. `valkyrie-restoration` validates this evidence catalogue.
Game-derived station logos, native captures, runtime implementation and
personal configuration remain withheld.

### Trainer input and wanted-level controls, 2026-10-12

A visible label does not establish a unique Dear ImGui widget ID. A quick
wanted slider and registered section shared an ID, producing the native conflict
warning. Give independent control groups explicit scopes and retain diagnostics.
Removing duplicate controls also makes the interaction clearer; an immediate
Clear/1–6 choice avoids a separate, easily missed Apply action.

Observe gameplay events without clearing the engine's keyboard, mouse or pad
state each overlay frame. Forward both press and release events, including raw
motion. Closing, focus loss and closing during a drag must release UI capture
and clear UI state; restoring a saved cursor clip can restore an obsolete lock.
State clearly when gameplay remains live, including typing and mouse clicks.
Intentional game pauses and scripted restrictions remain separate behaviors.

Explicit trainer stars need a different policy from natural crime progression.
Temporarily allowing selection is insufficient when subsequent native wanted
updates clamp it again. Keep any override local to the current player/chase,
restore both global story limits immediately and drop it when wanted is cleared.
Show actual state and resolve conflicts with a Never wanted toggle explicitly.
Forty-nine requested-star/story-cap combinations survived ten native updates
each, with FBI/army response checks, clearing back to natural story caps and
Never wanted conflict handling. Actual UI clicks also applied 5, 6 and Clear.

Render a trainer after the HUD's final font pass so mission text cannot cover
its controls. Inspect actual captures at supported resolutions. Native test
clicks must enter after backend polling, which can overwrite a test position,
and assertions must wait for queued game-thread actions to execute. A fixture
must select its intended probe rather than silently passing another scenario.

Use `valkyrie-rendering` for controlled capture comparisons and
`valkyrie-restoration` for the evidence catalogue. Neither tool performs native
GUI input tests. Private runtime implementation, native test instrumentation,
game-derived captures, personal configuration and logs remain withheld.

The 640×480 native test exposed a feedback-layout failure: inserting a two-line
confirmation pushed the star buttons partly outside the content clipping area.
Reserve stable feedback space and remove unnecessary blank rows, then click the
real controls again. Knowing a widget's ID and nominal bounds does not establish
that its visible area accepts a click. The corrected candidate passed at both
1280×720 and 640×480, with 289 and 276 hover-ID checks across eight pages and
scrolled controls, health/wanted search checks and 60 frames each of movement
and mouse-camera updates while open. A near-vertical camera view can make yaw
rotation appear tiny when comparing forward vectors; initialize an ordinary
player view and also verify consumed native mouse offsets before accepting a
camera test. These checks cover the sampled fixture, not every device or mission.

Run the nine demos and regression suite in the
[tool guide](../docs/VALKYRIE-DEVELOPMENT-TOOLS.md#reproduce-the-tool-checks),
then search the included evidence catalogue with `valkyrie-restoration`.
The new commands intentionally need explicit schemas, contracts, capacities,
conditions or symbol tables rather than inventing those inputs.

Public scope includes original offline tool source, helpers, synthetic fixtures,
tests, structured findings and these methods. Game binaries/models/textures/audio,
full extracted scripts, native runtime adapters, production hooks, personal
configuration, original saves, installation receipts and private logs are excluded.
Existing generated research and its checksums are unchanged. Prior visual/game
checks are attributed to committed records; new synthetic results are recorded
by this contribution's tests and CI. No installation, mod release or deployment
is performed to validate this knowledge return.

### Script-sound pool exhaustion and rejected ownership, 2026-10-12

A Windows x64 D3D9/OpenAL source-host crash was resolved against an exact
executable identity and matching PDB GUID/age. The faulting sound helper used
an allocation after the bounded script-object pool returned null. The small
dump omitted pool heap contents; it identifies the failing operation but cannot
establish which earlier sounds filled the pool.

Source inspection at [x87/gta-extended-2025 revision
f8142f1](https://github.com/x87/gta-extended-2025/tree/f8142f1a7cefcfd6bcd778ed8802e21c93b97c91)
found a separate ownership problem: rejected audio-entity creation and full
one-shot queues left objects outside normal service cleanup. In a controlled
native comparison, the pinned submission body with allocation guards retained
increased used object slots from 15 to all 256 after rejected requests. Restoring
rejection cleanup kept usage at 15 after 5,000 such requests. This proves the
tested leak mechanism, not the unrecorded sequence before the owner's crash.

The corrected candidate passed native tests at verified engine caps of 60 and
165. Each run exhausted the object pool, tested unavailable audio, rejected
invalid events and submitted 30 gameplay-frame bursts of 1,000 sounds. The
native 40-entry queue accepted its capacity, rejected overflow without leaking
objects/entities and reclaimed accepted objects through next-frame service.
The ownership lesson applies to bounded pools generally: allocation, submission
and successful enqueue are separate steps. Keep ownership until the recipient
accepts the object; explicitly reclaim failures and guard every allocator caller.
Increasing capacity alone does not repair a leak.

For reproduction with independently permitted native inputs, record the initial
pool usage, exhaust audio entities, submit more sounds than the object capacity,
then compare used slots. Separately fill the per-frame queue, verify excess
requests leave no allocated objects/entities, and allow a normal gameplay frame
to verify accepted objects are reclaimed. Preserve existing looping sounds and
use an owned fixture rather than the player's installation.

`valkyrie-diagnostics` was inspected and its synthetic demo executed with
`python valkyrie.py demo valkyrie-diagnostics --output work/audio-crash-diagnostics-demo`.
Its supplied-address/symbol-range contract does not decode minidumps or PDBs;
the native matching-symbol investigation used separate private instrumentation.
No private dump, PDB, address, runtime repair, test driver, game-derived fixture
or personal configuration is exported here. These results cover sampled sound
resource pressure, not every mission or all possible crash causes.

## Radio restoration evidence, raster alpha and stream namespaces (2026-10-12)

A Windows x64 D3D9/OpenAL candidate based on Extended revision f8142f1 was
checked with all nine original stations, off and one separately authored custom
station. Controlled native fixtures at 1280 by 720 and 640 by 480 checked rendered
artwork, common sampling and real retunes. Tests at a verified 60 FPS cap checked
nonzero volume and advancing decode positions in the added song sections.
This establishes those sampled paths, not every mission or third-party stack.

For historical artwork, separate a public design reference, community attribution,
a recovered game texture and an authored style adaptation. A fan-pack recolour
is not independent provenance. The [beta radio page](https://gta.fandom.com/wiki/Beta_Radio_Stations)
warns about speculative content. It preserves Head, Lips and K-JAH marks; a
[separate Double Clef promotional reference](https://gta.fandom.com/wiki/File:Doublecleff.jpg)
is also community-attributed. Requested image-generated adaptations remain
explicitly authored; they cannot be described as recovered alpha textures.
Unverified station recolours and billboard-based station inventions were excluded.

A transparent PNG does not prove transparent RenderWare output. These stock
radio textures are 64 by 64. A native RGB888 raster discarded imported alpha and
produced a black rectangle; RGBA8888 preserved it. Check effective raster format,
actual GPU pixels, visible ink bounds, common canvas dimensions and sampling.
Aspect-preserving fitting keeps a wide logo recognizable; matching canvas size
alone can still leave very different apparent sizes. Capture the station label
while visible, rather than after its normal two-second timeout.

Logical station IDs and audio stream IDs are separate namespaces. In this exact
pinned engine, logical station 12 collides numerically with the original water
ambience stream. Appending a new stream at 196 and mapping the custom logical
station preserves original radio, ambience, police and mission indices. A signed
preview byte cannot represent stream 196. Forward/backward navigation needs one
optional-station list shared by preview, selection and frontend controls. The
HUD may display a queued next station before the vehicle commits that choice.

Recompute stream lengths from active assets when an old audio cache cannot
represent the appended stream or replaced broadcast. Do not rewrite original
cache files during tests. Use game-relative override paths and reject overlong
filenames before copying into bounded legacy buffers. Direct fixture startup
must perform the normal game-music transition: MUSICMODE_NONE can leave a valid
station silent and make asset checks misleading.

For recordings, [Rockstar's PS2 credits](https://media-rockstargames-com.akamaized.net/rockstargames-newsite/img/manuals/en_us/GTATrilogy_GTAIII_PS2_Manual_M01.pdf)
and the [official Wash Him Off release](https://audiomack.com/rockstar-games/song/wash-him-off)
support song identity. They do not certify an alpha broadcast edit. Consecutive
chorus windows in a full community copy of Wash Him Off aligned with the short
stock Lips excerpt. A community-preserved PS2 Double Clef mix aligned with the
PC broadcast before and after an approximately 128.5-second insertion. The
community files' complete extraction chains remain uncertified. Appending a
verified song to the original broadcast is authored sequencing; an advert's use
of a song alone cannot establish its historical radio position.

Decoded duration matters for ADPCM comparison: one original PC container reported
about 1406 seconds while actual decoding yielded 1236.7 seconds. Align decoded
samples and confirm native seek/playback in the restored section. Container
metadata, a non-null stream and an icon on screen are insufficient audio proof.

The existing texture, rendering, restoration and pipeline families route this
work. The restoration catalogue validator was executed against the sanitized
findings below; it validates records, not historical authenticity or gameplay.
Private native changes, instrumentation, player settings, captures, original and
derived artwork, restored recordings and local asset receipts remain withheld.
No new public tool family or game payload is added by this findings return.

### Correcting optical size and a mismatched custom raster

Equal 64-pixel canvases did not make the radio logos equally sized. The first
adaptation export filled a 60-pixel square, while stock artwork had different
transparent margins and aspect ratios. A review sheet also enlarged adaptations
to 96 pixels beside 64-pixel originals. Correct the comparison scale before
judging it, then inspect visible ink bounds rather than canvas dimensions alone.
The owner's visual review correctly identified a remaining mismatch despite
passing GPU pixel agreement: that agreement tested loading, not aesthetic fit.

A revised candidate uses one centered 54 by 44 ink envelope on 64-pixel RGBA
canvases for all nine station designs and the original custom station. Keep
aspect ratios; different silhouettes cannot share both exact width and height
without distortion. The five retained stock designs change only in scale and
padding. A deliberately blocky original custom master and a 32-pixel runtime
raster had compounded pixelation; the revised master removes those blocks and
exports a true 64-pixel raster. Original/derived art and native implementation
remain withheld. This layout rule is authored presentation, not alpha evidence.

The 640 by 480 native check passed all ten texture comparisons, bounds, centering
and a 64-pixel custom raster assertion. At 1280 by 720 the 96-pixel HUD quad uses
an integer screen-pixel sampling grid. A software pixel-center resize alternates
different texels at this 1.5-times scale; it falsely flagged thin high-contrast
stock lettering. Comparing the actual grid reduced that mark's mean channel
error from over 15 to about 0.005 without changing the texture or acceptance
threshold. Test the renderer's sampling convention before altering authentic
art to satisfy an incorrect reference. Detach fixture hardlinks before writing
candidate assets, so tests cannot mutate the installed copies.

### Broadcast completeness, curation and pending recording inputs

A playable three-song loop with no adverts establishes streaming support; it
does not establish a station comparable to the original broadcasts. A proposed
expansion based on modern permissively licensed instrumentals was rejected when
the owner's intended direction became explicit: recognizable period artists,
memorable songs and album cuts. Licensing suitability and musical suitability
are independent checks. An authored custom playlist must still identify its
release cutoff, actual recording version, broadcast structure and missing inputs.

Local decoded speech recognition helped locate existing commercial spots, but
proper names were mistranscribed. Compare original context and references before
publishing names or trimming audio; a transcript is not an audition of the cut
boundaries. A coarse shared-spectrum search returned short matches rather than
complete advert boundaries. At that checkpoint, the revised mainstream playlist
was a proposal awaiting its recording files. No completed expanded broadcast, redistribution
rights or recovery of an original alpha station is claimed. Original audio,
private transcripts, candidate cuts and local library details remain withheld.

### Local full-broadcast assembly and validation

The subsequent local GTA III native candidate (0.2.145) uses eight recognizable
recordings originating by 2001 and six existing game adverts, arranged as an
authored 40-minute-59-second custom broadcast. Public official artist/label
uploads identify the actual recordings; later remasters, compilation masters
and music-video mixes must remain labelled as such. Upload availability is not
evidence of redistribution permission or an archival original master.

The [yt-dlp upstream documentation](https://github.com/yt-dlp/yt-dlp#usage-and-options)
describes the downloader used locally (2026.08.19 with its JavaScript runtime).
An individual Opus/AAC media URL failure did not establish that all ordinary
public formats were unavailable; another advertised format succeeded. The
lossy stream remains lossy even when stored in a FLAC working intermediate.
No accounts, protected downloads or private browser data were used.

Validate original broadcast boundaries on decoded samples. The six isolated
spots retained their opening and final spoken lines without adjacent station
IDs in local ASR checks. Correct proper names using context; those checks do
not constitute a human listening review. Two-pass loudness matching used
-18 LUFS/-2 dBTP, 32 kHz stereo, 192 kbit/s MP3, five-millisecond edge ramps
and 250-millisecond segment gaps. Full decoding confirmed all fourteen chapter
durations and no sample clipping. Exact recording hashes and chapter receipts
stay local with the restricted audio.

Use a separate optional broadcast location with explicit ownership receipts.
Core upgrades should preserve that location; unknown local mixes must never be
overwritten. Replacing a directory entry rather than writing through an existing
hardlink prevents test-fixture updates from changing the installed file.
Synthetic preservation, receipt-integrity and hardlink tests passed. Original
game broadcasts and commercial audio, combined mixes, private transcripts,
captures and runtime implementation remain withheld from Workshop.

Native D3D9/OpenAL checks sought an advert break and the last 1.5 seconds of the
assembled broadcast through the ordinary car-radio service. The active length
was 2,459,546 ms; stream 196 retained logical station 12, nonzero volume and
advancing positions. At the end, playback returned to the beginning and advanced
again. A brief stopped-stream state during natural EOF/service restart requires
a bounded transition check plus a final playing/position assertion; requiring
continuous `IsPlaying` across every frame incorrectly flags that transition.
Retuning away to off and Head remained valid. These are sampled native checks,
not a claim that every listener heard the entire broadcast without interruption.

### Compare custom radio loudness with the active broadcasts

A GTA III native 0.2.145 playback comparison on 12 October 2026 found that the
previous custom broadcast was much quieter than the game. The earlier -18 LUFS
setting matched its own segments; it did not establish parity with other
stations. Full decoded measurements using FFmpeg 9.0.1 found these levels:

| Active broadcast | Integrated loudness, LUFS |
| --- | ---: |
| Head, with its local song restoration | -10.53 |
| Double Clef, with its local PS2 broadcast | -8.44 |
| K-Jah | -9.67 |
| Rise | -9.86 |
| Lips, with its local song restoration | -9.46 |
| Game | -9.96 |
| MSX | -10.48 |
| Flashback | -10.96 |
| Chatterbox, measured separately as speech programming | -10.40 |
| Previous custom broadcast | -18.26 |

The eight music stations have a median of -9.91 LUFS. Measure the files actually
resolved by the installed radio service, including optional replacements, rather
than assuming the original archive or an arbitrary delivery target is correct.
These values describe the tested inputs, not a universal GTA radio preset.

The [FFmpeg filter documentation](https://ffmpeg.org/ffmpeg-filters.html#loudnorm)
explains that a requested linear loudness correction can fall back to dynamic
normalization when its peak constraint cannot be met. Simply changing that
target was unsuitable in this test: the louder candidate measured -10.96 LUFS
and +2.40 dBTP after MP3 encoding. It was rejected before installation. Additional
compression trials also missed the combined loudness/peak requirement. Check
the output after resampling and lossy encoding; settings and intermediate peaks
alone do not establish the result.

The accepted local mastering used measured fixed gain, four-times oversampled
peak limiting at -3 dB, five-millisecond attack, 50-millisecond release and
disabled automatic makeup. Re-measure each PCM segment and refine its gain
within bounded attempts. The final 32 kHz stereo/192 kbit/s MP3 measured
-10.3 LUFS with -1.6 dBTP, approximately 8 dB louder than the previous mix.
All fourteen encoded chapters measured -10.3 to -10.2 LUFS; their original
durations, sequence and boundaries remained unchanged. Both the full mix and
every encoded chapter must pass a 0.6 LU target tolerance and a -1 dBTP ceiling
before accepting the output. EBU R128 measurement and limiter documentation
are in the [FFmpeg audio filter reference](https://ffmpeg.org/ffmpeg-filters.html).

Equal file levels are only one part of the comparison. A native D3D9/OpenAL
fixture exercised all nine original stations and the custom station through
ordinary car-radio service at music master 64. Every settled stream was playing
at volume 49 with retune ducking cleared. The shared music/fade/gain path had
no custom-station attenuation. Synthetic encoded-audio tests include differing
input levels and transient peaks; installation ownership, receipt integrity
and hardlink preservation tests also passed. These measurements and native
gain checks do not constitute a human listening review or verification of
every mission, mixer setting and speaker setup. Audio, private receipts,
captures, local paths and runtime implementation remain withheld.

## 2026-10-31: limits of module instruction-sampling rankings

Question: can a classic GTA San Andreas PC 1.0 x86 diagnostic rank arbitrary
loaded mods by CPU, GPU, RAM and lost FPS without instrumenting their source?
A bounded native Windows fixture validated a narrower method: sampling the
oldest process thread's instruction address and mapping it to loaded images.
An optimized MSVC x86 host repeatedly called a separate synthetic busy DLL;
96 snapshots landed in that DLL and ranked it first, with zero failed samples.
The two-second capture completed and the host continued. This is module
attribution evidence, not a gameplay or overhead benchmark.

Instruction snapshots can include waits and omit work performed on other
threads or inside the engine/driver on behalf of a mod. They must not be
labeled CPU-time percentages or marginal FPS loss. Likewise a module's PE image
virtual size is not its heap allocation or resident RAM. Report unsupported
per-mod GPU time, heap RAM and FPS cost as unavailable. Data-only mods have no
executable module to rank by this method. Synthetic tight-loop attribution does
not establish accuracy for an arbitrary optimized game stack.

Microsoft documents the deadlock risk of
[SuspendThread](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-suspendthread).
An experimental sampler can restrict the suspended interval to
[GetThreadContext](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getthreadcontext)
and resume before allocation, file I/O, module lookup or symbol processing;
this constraint does not establish compatibility with every injected mod.
[MODULEINFO](https://learn.microsoft.com/en-us/windows/win32/api/psapi/ns-psapi-moduleinfo)
defines image virtual size. Process-wide CPU time and working/private memory
measurements need labels distinguishing them from mod-specific attribution.

[Tracy](https://github.com/wolfpld/tracy) was reviewed as an instrumentation
integration reference; it does not automatically add zones to arbitrary existing
ASIs. [StackWalker](https://github.com/JochenKalmbach/StackWalker) was reviewed as
a symbol-walking reference; symbol walking was excluded from this fixture to
avoid shared in-process DbgHelp state. No source from either project was used.
These were documentation reviews, not builds of those upstream projects.
The fixture, runtime implementation and local reports remain withheld under
the runtime-code boundary. GTA frame-overhead, visuals and gameplay acceptance
remain untested. CLEO validation is not applicable to this native method.

A subsequent native x86 fixture verified a layered desktop panel with
click-through/no-activation styles, hidden while its process lacked a focused
game window. An off-screen GDI DIB fixture exercised ranking bars, process
metrics, long-name truncation and explicit unavailable-cost labels. This
validates those fixture paths, not in-game visibility. A desktop overlay can
follow a windowed/borderless client without adding a renderer hook, but cannot
be assumed visible over exclusive fullscreen. Focus, minimize, positioning,
scaling and rendering overhead still need owner-controlled game acceptance.
Microsoft's [layered window documentation](https://learn.microsoft.com/en-us/windows/win32/winmsg/window-features)
and [SetWindowPos contract](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowpos)
define the relevant composition, click-through and no-activation behavior.

## 2026-11-18: grounded objects and reused textures can still be wrong

Target: classic GTA III assets in a source-integrated re3 D3D9 world, inspected
with Blender 4.5.8 and a separately installed DragonFF parser/exporter. Two
misplaced guardhouses revealed a gap in support-only validation: inverted local
geometry required the original IPL's 180-degree X rotation. Ground contact
passed before semantic orientation was checked. In the inspected III
simple-atomic loader path, the DFF authoring frame is replaced; preserving a
frame hierarchy in an editor does not establish runtime placement. This is a
target-specific finding, not a rule for every GTA model or skinned clump.

Texture byte reuse also failed to establish road appearance. The inspected
native donors used geometry surface coefficients (1,1,1) and material
coefficients (1,0.05,1), while the generated exports held (0,0,0) and
(1,0.5,0.88). In this exporter, Blender roughness feeds RW diffuse. Correcting
those fields requires version checks and export readback; a parsed DFF cannot
necessarily be serialized without losing or rejecting extensions. Keep plugin
bytes, native UV scale, prelight, alpha and dictionary bindings independently
verified. These measured donor values are not a universal material preset.

[GTA Scout](https://github.com/Dryxio/gta-scout) remains the discovery dependency.
The [maintainer fork's explicit scene audit](https://github.com/darkcenturies/gta-scout/commit/3d91cff)
adds synthetic checks for orientation, support gaps, mirrored transforms and
texture/material parity. The four new tests passed, as did two Node helper
tests. The full Windows Python run had 220 tests with two unrelated errors:
symlink creation lacked a privilege, and the bundled annotation pack failed
its digest check; one optional test skipped. This is not a clean full-suite
result. No installed game, visual equivalence or retrieval benchmark is claimed.

For effects, distinguish cooling-water vapour from combustion exhaust using
[operator photographs and explanation](https://nuclear.duke-energy.com/2021/10/14/cooling-towers-what-are-they-and-how-do-they-work).
The inspected tyre-smoke primitive applies strong velocity damping, which can
concentrate reused particles near a terminal rise height. That is a plausible
mechanism for an apparent ceiling, not proof of a collision plane. A scoped
age-based motion/fade change must preserve native particle allocation/removal
and reset ownership before pool reuse; it must not change all vehicle smoke.
Source tests at 30, 60 and 165 Hz are distinct from a moving in-game review.

Record every correction as observation, original evidence, identified cause,
scoped edit, exported-file measurements, reviewed views and remaining runtime
acceptance. Mechanical clearance does not prove believable city layout. Broad
and street-level views remain necessary for road purpose, supporting banks,
fence continuity and pipe endpoints. Game assets, screenshots, runtime adapter
implementation and private receipts are withheld; the shared result is the
method and the game-free audit fixture. CLEO tooling is not applicable here.

## GTA III and Vice City field review, 14 December 2026

### Choose the date before changing the street

A photograph dates a visible detail. A production decision can select a day
to compare against even when the executable date is unknown. Record those
dates separately. For classic PC GTA III and Vice City on Windows x64, the
paired Direct3D 9 comparison family used the [Hezkore December 10 sources](https://github.com/Hezkore/hez-gta-re3/releases/tag/nightly-2026-12-10)
at re3 `4b9007403805304b0c8eeb1f87a40b46ac99b9eb` and reVC
`c94a1d65f8cd0afc35fa4c535c2a8f42ca96f435`. The builds tested downstream
have local changes. Other targets are identified separately below.

The [early still listing](https://www.igrandtheftauto.com/gta3/images/3158-gtaiii-first-official-gta-iii-screenshot)
attributes an early image to January 2, 2001. It shows a stepped roofline,
a side street, shop fronts and a cool night palette. A straight row of blue
awnings in [May floor footage](https://www.youtube.com/watch?v=xyGkB5D7fB8&t=147s)
does not identify the January corner. In a separate 33-second, 240 × 180
GTA III trailer on a locally supplied press disc, frames at 18.83, 19.30
and 19.80 seconds show dark shop fronts with bright narrow door panels.
There is too little detail to set a replacement sign font. Record the
opening slate of the actual clip before quoting a timestamp. A compilation
and the extracted recording may start on different frames.

1. Pick two fixed anchors plus a third check point. Match the camera,
   focal length, weather and clock. Compare a direct press still and
   filmed screen separately. Keep the whole frame next to the detail.
2. Trace curb, steps, shop bays, posts and rail supports. Separate an
   obscured object from a confirmed removal. In an earlier comparison,
   five signal removals in Chinatown and four in Trenton left two road
   signs in place. Only some streets were identifiable. The footage could
   not settle foliage species, pump layout or the entire stadium district.
3. Switch one layer at a time. A distant Portland block asked for
   `block_maindraga`. The assigned dictionary lacked it while `indust1`
   contained it. A prior fixed-camera substitution restored the windows.
   Read the effective definition for model 970, inspect both dictionaries
   and check that other materials still resolve. Drive across both draw
   distances before accepting it. Repainting the wall would hide the cause.
4. Check collision at the edge, base and top. One buried box shared the
   horizontal origin of the one above ground. A bridge remained visible at
   distances 254 and 261, but that pair says nothing about adjacent police
   or hospital models. Repeat for their own transitions.

### Count definitions, instances and overrides separately

Read the selected world list, then its object definitions and placements.
Index model numbers within each game and edition. Keep file and line, model
name, texture dictionary, source section and optional layer. Join placements
by number and report mismatched names. Count distinct geometry separately
from installed copies. A building may be split across an entire block and
several distant substitutes. Do not equate an object row with a building.

A read-only review of eight selections on December 14 found all 85,027
listed placements resolved by number, but five names disagreed. Two were
tree entries in an early Portland study. Two palm entries and a hotel
entry in a Vice City study made up the rest. Inspect the active geometry
before changing an alias. A vegetation selection removed 573 placements
in one comparison. It also addressed faces incorporated into shared models.
Check paths and ground textures, shadows, distant substitutes and collision
after any such edit.

For a reproducible small test, define two objects in a permitted fixture,
place the first twice and the second once under a stale name. Add an
unselected directory with an alternate first model. Expect two definitions,
three placements, one name discrepancy and one separate candidate. Change
the selection and check again after a normal exit and restart.

### Test surfaces in motion

- Compare road, sky, cloud edge, window, door and wall separately. In a
  previous four-patch road trial, mean brightness error fell from 30.3
  to 5.1. A later review counted 23 closer regions, three worse and ten
  too close to call. Neither result certifies a whole frame. On Chinatown
  doors, restoring the glass brightness revealed notices without changing
  the artwork. Check the neighbouring pavement and the halo independently.
- For contact shading compare the same frame with and without the effect.
  A prior depth-based pass measured zero darkening on a flat door, 1.3%
  at a seam and 15.7% on trousers. That path needed readable depth,
  multisampling off and no competing graphics provider. A difference
  picture exaggerates small changes. Inspect the ordinary image too.
- Turn a car under a lamp. Preserve panel gradients, sharp seams, glass
  transmission and visible seats. Check the handle on both opening doors,
  the damaged part and the distant version. Compare each roof sign from
  both sides. Test headlights through travel, fade and source removal.
  Record alternating red and blue glows and illumination on the road
  separately. A still cannot verify flash timing.
- A railway trial with solid sleepers obscured the underside. A flat
  transparent deck with raised rails retained gaps and the silhouette.
  Inspect tips through the mesh, curved joins, crossing supports and
  distant views. A cooler train paint trial looked too blue at dusk.
  Test moving doors at a real stop before treating a frozen pose as a fault.
- Compare a face in ordinary play, both outfits and its speaking head.
  A clothing image can contain an unused face. One comparison gave a
  stronger match for an early face than the retail one. That does not
  date the mesh or establish who made it. Hold undated substitutes apart.
  For crowd changes, test each group, a return to the original selection,
  and a reload where a different override targets the same model.

### Separate the booth experience from a story game

A short GTA III booth capture supports a visible red timer and radar.
It does not establish a fixed radio station. In longer clips, Trenton and
Chinatown become readable in different shots. Record their baseline and
width at a common scale. A 640 × 480 comparison put the Trenton label
around 110 pixels wide. Letterform, colour and pause behaviour on a filmed
display remain estimates. An independently chosen night start and delivery
route are authored choices. Test start, timeout, retry, full pause,
ordinary exit, new story, load and save isolation separately.

Check radio edits on a retune and scanner speech during actual play.
Restored dialogue belongs with its subtitle and language. Listen with the
edit off after restart as a control. Fragments or sampler edits cannot
establish an original playlist. Compare fonts, pager, timer, district,
portrait and radar as separate layers. A whole replacement dictionary
can obscure individual additions.

### Diagnose missing models, broken transitions and package drift

Read the effective archive position and length of each requested model.
An earlier GTA III test expected four sectors for a replacement but read
the first 8,192 bytes of a 10,644-byte earlier object. Loading stopped in
its materials. Releasing the partial list and later destroying its owner
exposed a second cleanup. Batch only consecutive ranges in the same archive
and leave a failed load safe to clean up. A prior controlled retry read
12 and four sectors separately and loaded all three requested objects.
Repeat cold, revisit, cancel, quit and relaunch. A crash while freeing a
model alone cannot identify the original corruption.

A deferred first frame once let a menu transition run before its first
update. Test a stalled first tick, normal start, minimize, pause and return.
Compare exclusive and borderless capture with the game started first.
A window appearing in a recording application is distinct from a saved
movie that actually contains moving gameplay.

Check every distribution independently of the working copy. Two valid
archives with new title and credit files still lacked a newer railway.
Compare selected files by decompressed content, record deliberate local
exclusions, then extract cleanly and run each shortcut with permitted
original inputs. Test the actual choices after restart. A passed archive
integrity check cannot stand in for that run.

The review consulted [Dryxio routes](dryxio-catalog.md), inspected dated
test reports and used local read-only file and model counts. It did not
run CLEO, GTA Flow or an editor for this section. Prior measurements above
describe the tested scenes only. Game assets, private correspondence,
working installations and downstream code remain with their owners.

### GTA III cutscenes from first frame to returned control

**Review dated 14 December 2026.** The target is classic GTA III PC data on
Windows x64. This is a review of earlier isolated runs and current source,
with no fresh game launch. The [extended re3 scene manager](https://github.com/x87/gta-extended-2025/blob/f8142f1a7cefcfd6bcd778ed8802e21c93b97c91/src/animation/CutsceneMgr.cpp)
and [Hezkore re3 scene manager](https://github.com/Hezkore/hez-gta-re3/blob/4b9007403805304b0c8eeb1f87a40b46ac99b9eb/src/animation/CutsceneMgr.cpp)
separate loading, body animation, head attachment, start, finish and cleanup.
Track each stage. A successful load can still leave a duplicate head, a
silent scene or an unresponsive player. These are native engine checks.
The Dryxio catalog's CLEO resources did not run.

#### Make every revision identifiable

Use a permitted local game installation and an isolated save. Write down
the script, mounted assets, actor choices, language, renderer and exact
build before recording. Keep design excerpts, retail playback and new
performances separate. In the [itemized early design excerpts](https://gtaforums.com/topic/991814-gta-3-design-document-itemized-from-gtaseriesvideos-video/),
three people leaving a bank in ski masks and the rival gang named the Masks
are different groups. The early ambush and later Catalina betrayal need
separate scene descriptions. A later scene mentioning Catalina does not
date the opening or establish which draft was playable.

#### Check faces, motion and camera cuts

- On the Hezkore Direct3D 9 target, seven player appearances were exercised
  in two outfits. All 21 scene models loaded with their animation frames
  and textures. Test the saved choice through both clothing changes.
  Capture a front view, profile and speaking close-up of each affected
  actor. A disabled replacement folder still visible to an automatic
  asset scan produced a second head. Check the files actually mounted.
- Keep the original mouth weights when changing hair. In one comparison,
  matching 31 seam positions preserved the moving edge of a bun. Inspect
  the join during speech and head turns. Another preview showed a damaged
  eye because one triangle table assigned every face to the same material.
  The native draw groups instead assigned 153 triangles to the face and 15
  to the pupil. Correcting the preview reader preserved the original asset.
- For a new performance, reopen the saved animation with authoring callbacks
  disabled. Check feet against the floor, the hand against its prop and
  the actor's travel over the whole shot. One speaking test compared 12
  reopened poses with a speech envelope and confirmed closure during
  silence. This measures jaw timing. Phoneme accuracy and game playback
  require separate review.
- Read position, target, roll and field of view together. The
  [extended re3 camera reader](https://github.com/x87/gta-extended-2025/blob/f8142f1a7cefcfd6bcd778ed8802e21c93b97c91/src/core/Cam.cpp#L3638-L3705)
  advances past intervals of 75 milliseconds or less while scanning
  eligible keys. Scrub both sides of each cut. In *The Chaperone* an
  isolated failure reproduced with both original and alternate actors.
  Five projected camera points were invalid during the transition.
  A subsequent run finished the opening after the renderer skipped the
  invalid scan. Check the next visible frame and the next camera move.

#### Follow the sound, captions and input

1. Play the bank scene (`BET`) and bridge (`JB`) in full, then repeat with
   an actual key press and release during the bank scene. One adapted
   opening bypassed the bridge on that branch. Calling the bridge finish
   routine directly missed it. A 2560 × 1440 test with 8× antialiasing
   recorded four alternating replies after a skip at 516 milliseconds.
   Its fixed 60 Hz simulation and sampled stills cannot establish real-time
   performance. A previous edit hid about 15 seconds of silent waiting.
   Keep the entire transition in the review copy.
2. Count the first objective once, move the player and verify the next
   dialogue starts. Holding all script work until a title clears also
   delayed world setup in one trial. Deferring the conflicting message and
   speech alone allowed the world to continue loading. Pause during speech,
   then resume and check the last word before the next speaker.
3. Compare the sound the game selected with the subtitle key for that
   language. One replacement required `C1_TEX.MP3` and a single
   `CAT2_D` text change. Decoding the five candidate streams verified the
   files only. Listening through the complete scenes remains open.
   Keep typing sounds on silent replies and identify music added in editing.
4. Earlier checks covered 24 portraits and 17 phone scene names across
   four locations. Verify that portraits have distinct names from world
   actors. A matching name once replaced a whole pedestrian with a head.
   Check the handset against the moving hand, headroom, line wrapping and
   street labels in both narrow and wide views. Exercise the missing-image
   subtitle fallback and device recreation. Direct3D 9 requires matching
   [colour and depth sampling](https://learn.microsoft.com/en-us/windows/win32/api/d3d9/nf-d3d9-idirect3ddevice9-createdepthstencilsurface)
   and a [resolved target for readback](https://learn.microsoft.com/en-us/windows/win32/api/d3d9/nf-d3d9-idirect3ddevice9-getrendertargetdata).

#### Repeat the transition in the destination engine

An earlier Windows x64 Direct3D 11 study using reVC revision
`771cd998eb15381bceb09602be8ea1f0dd1489e2` replayed the GTA III opening.
It loaded 13 vehicle recordings, sampled one moving car at five points,
observed audio advancing and found zero retained tracks after cleanup.
It replayed the bridge and then opened a Vice City scene in the same
process. A missing object definition had previously caused invalid bridge
motion even though the scene files loaded. Check scene object properties,
travel paths and residual movement as well as assets.

Repeat at normal speed, skip, save, restart and load the checkpoint.
The prior run recovered player control at the bridge. The next mission,
subsequent saves and other engine revisions need independent checks.
Game files, recordings, working saves and runtime changes stay outside
this guide because their rights and distribution scope differ from the
public method.

### Vice City coastline studies and the limits of a printed map

**Question.** How much of an earlier street layout can the Sunshine Autos
race board establish? The 14 December 2026 review covered classic PC Vice
City and prior isolated Windows x64 reVC D3D11 map tests. The documented
source pin for that test family is
`771cd998eb15381bceb09602be8ea1f0dd1489e2`. The original test executable
was unavailable for a fresh hash check. These observations do not certify
other reVC builds.

**Reproduction with a locally supplied game.**

1. Compare the race board with a 1,024-pixel square retail radar. Align
   nearby junctions that survive in both images. Reserve several junctions
   as independent checks. Mark lines crossing folds and softened edges
   separately. [Smallo’s map study](https://smallo.au/a/gta-vice-city-early-map)
   and the [city change list](https://www.grandtheftwiki.com/Content_Changes_in_GTA_Vice_City#City)
   give comparison leads.
2. Check both the close model and the distant island model before removing
   a landmark. Inspect the active world list and its placement files in the
   actual edition under test. A successful image from another installation
   does not establish that the same map is active.
3. At a coastline change, compare ground and collision heights at unchanged
   foundations, across the new join and along the full water route. Check
   retaining walls, the visible water surface and the distant coastline from
   above, from the road and at boat height. Then drive the routes, follow
   traffic, and check mission destinations and the in-game radar separately.

**Results and corrections.** The earlier alignment used 22 shared landmarks.
Across six independent checkpoints the reported error fell from 5.9 to 5.4
pixels. Washington Beach still differed by roughly nine pixels. A recount
of the comparison records found 11 visible differences, two differences in
drawing detail and five unresolved readings. For example, the print omits
the North Point Mall outline, but the distant model shows a recognizable
mall. A trial removal was reversed. Missing cargo ships or buildings on a
print alone cannot establish that they were absent in play.

Earlier Fort Baxter and Vice Port trials exposed poor shoreline joins and
buried structures. The revised tests preserved the compound elevations,
sampled 2,629 existing ground points and checked the runway across its
width. Samples along the canal had water and no blocking terrain. Ground
and water-level views supplemented the aerial comparison. The exact canal
bend remains an interpretation. The radar and some mission destinations
still described the original terrain.

**Verification limits.** This review used PowerShell `Get-Content`,
`ConvertFrom-Json` and `Group-Object` to inspect and recount the comparison
records. It also checked the world list against the expected additional map
registrations. They were absent in the separate playable installation.
The prior test recorded 312 textures decoded with
[Dryxio’s GTA Scout](https://github.com/Dryxio/gta-scout). The original
tool revision was not recorded. Texture decoding cannot verify traffic
or physical access. No game, editor or mission script was run in this review.
A continuous boat trip, traffic behaviour and complete mission progression
remain open. Game images, models, executable inputs and implementation
files are withheld because their redistribution is outside this research note.

### Verifying a Liberty City mission in a Vice City host

**Question (14 December 2026).** How far does a script import take a
two-city game? The comparison used classic PC data and Windows x64 Direct3D 9
targets based on [Hezkore’s 10 December nightly](https://github.com/Hezkore/hez-gta-re3/releases/tag/nightly-2026-12-10).
The upstream pins were re3 `4b9007403805304b0c8eeb1f87a40b46ac99b9eb` and
reVC `c94a1d65f8cd0afc35fa4c535c2a8f42ca96f435`. The two-city work is a
downstream experiment. Both installed version labels agreed with the nightly.
The labels alone cannot establish binary equivalence.

**A command with the same name consumes different data.** In
[re3’s timer handler](https://github.com/Hezkore/hez-gta-re3/blob/4b9007403805304b0c8eeb1f87a40b46ac99b9eb/src/control/Script2.cpp#L164-L170),
`DISPLAY_ONSCREEN_TIMER` reads a global variable reference. In
[reVC’s handler](https://github.com/Hezkore/hez-gta-re3/blob/c94a1d65f8cd0afc35fa4c535c2a8f42ca96f435/src/control/Script2.cpp#L169-L177)
it also consumes a direction argument. A nonzero value selects the
[countdown path](https://github.com/Hezkore/hez-gta-re3/blob/c94a1d65f8cd0afc35fa4c535c2a8f42ca96f435/src/control/OnscreenTimer.cpp#L109-L137).
Copying only the original operands risks reading the next instruction as
data. Rebuild branch destinations after encoding all changed operands.

**Reproduce the source check.** PowerShell 7.7.0 was used to read the two
public files in memory. This shortened command repeats the comparison.

```powershell
foreach ($rev in '4b9007403805304b0c8eeb1f87a40b46ac99b9eb','c94a1d65f8cd0afc35fa4c535c2a8f42ca96f435') {
    $url = "https://raw.githubusercontent.com/Hezkore/hez-gta-re3/$rev/src/control/Script2.cpp"
    $lines = (Invoke-RestMethod $url) -split "`n"
    $lines | Select-String 'case COMMAND_DISPLAY_ONSCREEN_TIMER:' -Context 0,10
}
```

**Downstream observations.** A read-only source review with Git 2.51.2
found four translated driving challenges and a story controller that
reached the save action after the first job. The larger mission index did
not provide a transition to the next contact. Earlier play checks had
reached three distinct starts. That evidence stops short of an entire
campaign. A separate local inventory found companion dialogue but no
optional opening music cue. The scene checks for that cue before starting,
so a successful spawn cannot establish that the film played.

**Checks to run on a permitted test installation.** These are acceptance
steps, not new gameplay results.

1. Translate a timed checkpoint with one fixed coordinate and one stored
   coordinate. Apply each axis offset once, remap the vehicle and sound
   identifiers, and give imported variables separate storage. Confirm the
   timer counts down, the next instruction executes, and retry resets the
   checkpoint without changing another course’s best time.
2. Run continuously from a cutscene through the first passenger pickup,
   arrival, first job, save and cold reload. Record the first point that
   fails. Inspect actor placement, facial motion, camera, chase timing,
   subtitles and sound independently. A jump to the destination skips the
   very handoff under test.
3. Give each playable route a different location and objective. Switch on
   foot between jobs, then save and restart. Verify each checkpoint and
   ensure the paired route cannot start the solo prologue. Fly both ways,
   skip one flight, and check landing height, control and passenger state.
4. Compare a fresh start with and without a permitted, correctly timed
   audio cue. Pause, resume and skip. Compare the cut to the audio playback
   position across a frame stall, then check that loading a save does not
   replay the introduction.

No engine build or game launch was performed for this review. CLEO tools
would not validate native engine handlers. Private adaptation code, game
files, saves and recordings are withheld. The public source comparison
requires none of those inputs.

## Map field checks

18 December 2026. The [map editing field guide](../docs/workshop/MAPPING.md)
turns five cases into repeatable tests. These are authored reconstructions
on Windows x64 derivatives of classic GTA III and Vice City. The tests below
used permitted local inputs. They establish no claim of recovered design intent.

| Case | What was reviewed or repeated | What remains open |
| --- | --- | --- |
| [Police headquarters](../docs/workshop/MAPPING.md#police-headquarters) | Earlier sector comparison found four changed records of 145. This review repeated the deck geometry and light check. | Drive beneath and above the deck, then repeat at night. |
| [Liberty Campus](../docs/workshop/MAPPING.md#liberty-campus) | Cross-sections of installed model and collision verified supports, passages and both recessed wall panels. The two pickup offsets come from the earlier script review. | Collect both pickups on fresh and existing saves. |
| [Hospital driveway](../docs/workshop/MAPPING.md#hospital-driveway) | Repeated 399 transverse sample pairs on each of three surfaces and five travel lines. The largest step measured 0.00009253 units. | Actual wheel movement and night lighting. |
| [Chinatown street](../docs/workshop/MAPPING.md#chinatown-street) | Repeated island and terrace asset checks. Signal counts are from the earlier field review above. | Repeat the street walk with each map layer enabled. |
| [Vice City bridge](../docs/workshop/MAPPING.md#vice-city-bridge) | Repeated geometry and route tests including both lateral offsets at the airport approach. | Observe live traffic on both legs after reload. |

The geometry review used Python 3.11.8, NumPy 1.26.4, SciPy 1.15.3,
Shapely 2.1.2 and a local DragonFF gtaLib installation marked 0.0.2. Its exact
revision was unavailable. The upstream links in the guide identify documentation
consulted separately. No editor or CLEO script was run. Gameplay and asset
distribution remain outside this check. Original scene assets belong to
their respective rights holders. Game files, scripts, reference frames,
installation details and private revisions are withheld.

To reproduce the catalogue check with public inputs, run this from the
repository root. Choose an unused report filename on each run. The command
checks evidence records and their sources.
The field guide explains how to repeat the measurements on permitted maps.
Python 3.11.8 validated 48 records using the registry entry
`workshop/tools/gta3/valkyrie_restoration.py` at SHA-256
`88bb61eba7076cf5b9767c141b6ec825c533c7e370a07bf736fdb5bd4e77811c`.
The reviewed catalogue had SHA-256
`7b7ffb5079f65daf9fc9e561fc38af6879987059e63b769bdaf121c54ee7b258`
with Windows checkout line endings. Future revisions and line endings may differ.

```powershell
python valkyrie.py run valkyrie-restoration -- research/gta3-public-findings.json --root . --output work/findings-report.json
```

## Portland chronology

**Classic model bounds, 19 December 2026.** A GTA III PC map check at
Workshop revision `c8a51d7` found a 12-byte error in the first morph
target offset. Comparing the packed library ID directly with `0x34000`
skipped the legacy surface coefficients for `0x0800ffff` and `0x0c02ffff`.
A plausible box could have an inflated first axis. This was an indexing
error. It does not establish a misplaced building in the game.

The revised reader decodes the version first. With Python 3.11, run
`python tooling/source/workshop/deploy/test-world3d-index.py` from the
repository root. The synthetic triangle has spans (6, 6, 4) and reach
15. The two packed legacy cases previously returned 4. All five version
cases now return 15. For nine single-geometry map inputs, doubled half
extents agreed with the vertex spans decoded by
[DragonFF](https://github.com/Parik27/DragonFF) to within 0.00001 local
units per axis. The check used resolved model bytes and did not test
archive selection, in-game visibility or collision. Licensed inputs and
local captures remain private.

19 December 2026. A [two-camera review](../docs/workshop/MAPPING.md#portland-chronology)
tested whether one school-area frontage could date an entire GTA III scene.
The earlier street study distinguished the 950/968 and 961/970 pairs. The
new comparison traced rays through the car-park view to 733, 906 and 950,
then checked 950 from the other side of the junction. The pale building
has stronger support in the bus picture than a row of shops on its end
wall. Its exact window grouping remains uncertain.

The review used permitted local classic PC data and reconstructions on
Windows x64. Python 3.11.8, NumPy 1.26.4 and SciPy 1.15.3 transformed
local vertices using the placement scale and rotation before intersection.
For the render convention used here the quaternion was (x, y, z, −w).
Check a non-symmetric building before reusing that convention.

OpenCV 4.13.0 SIFT matching followed by an affine fit proposed repeated
views. For example, a wider frame and the left panel of Rockstar’s later
comparison share the running figure, bus and crossing. Treat them as one
exposure. A railway truss or repeated windows can fit independently of
the street. Reject a match confined to one such patch.

For the catalogue pass, 632 numbered plates were indexed separately from
43 recordings and four magazine details. Among later image groups, 21
pairs had at least eight geometric inliers against dated reference sets.
Of those pairs, 18 reached 100 inliers. For reproduction, index the
press and newspaper groups first, convert frames to 410 × 290 grayscale,
retain up to 370 SIFT features, and search the pooled descriptors with
FLANN (four trees, 28 checks). Require the nearest distance below 0.72
times the second distance. Fit a partial affine transform within four
pixels and inspect the distribution of inliers. These are candidate
thresholds for this corpus. Repeated architecture and changes of crop
can defeat them. A similar gallery date is not a second exposure.

Two negative controls matter. The [E3 disc catalogue](https://hiddenpalace.org/Rockstar_E3_2001_Press_Kit)
records files from more than one year. A February press reel on that
disc retains its February slate. Likewise, a promotional vehicle render
establishes an art variant but cannot date a working traffic population.
Keep an unplaced group when a source has no useful time bound.

Two installed profiles reached gameplay in native D3D9. Model vertices,
faces, UVs and collision shapes were checked separately from gameplay.
The sightlines were evaluated in offline renders. The tests did not
reproduce the historic camera on PS2 or establish a development milestone.
Original pictures, game files, local configurations and logs are withheld.
Run `python tooling/check_inventory.py` and
`python valkyrie.py run valkyrie-restoration -- research/gta3-public-findings.json --root . --output work/findings-report.json`
to check the guide and catalogue structure. These checks do not date images.
The Workshop reference was `ef7a998`. The restoration validator
(`workshop/tools/gta3/valkyrie_restoration.py`, SHA-256
`88bb61eba7076cf5b9767c141b6ec825c533c7e370a07bf736fdb5bd4e77811c`)
checked the public evidence records. The inventory check covered 15 field
cases and 102 tool and support entries. All 54 archived checksums were
verified on Git blobs to avoid Windows text conversion.

## Production field checks

On 18 December 2026 a Windows x64 offline review examined classic PC
GTA III and Vice City derivatives. See the [production guide](../docs/workshop/PRODUCTION.md)
for independent reproduction with permitted inputs. The guide also links
the separate San Andreas test route. Results from one rig or archive do
not establish support for another. Dryxio's GTA Scout at revision
`0afb8d966a17085fa4ac059875f81402d608377b` informed the asset lookup and
Blender review steps. The revision and reader context matter. No CLEO
script, game, voice generator or live server ran in this review.

- A ten-point identity comparison on a permitted head reference returned
  zero displacement. A synthetic offset returned three pixels, and unequal
  dimensions suppressed the distance. The traced head study assigns lateral
  depth explicitly. Only a separate angle can challenge that assumption.
- III material and face regressions exercised opaque paint selection,
  panel topology, lip adjustment with upper-face preservation, eye material
  separation and rejection of missing materials and unexpected topology.
  The motion crop retained rotations and non-root tracks. Native lighting,
  speech, body contact and driving remain outside these results.
- The Vice City intro trace covered skips around a camera cut and missing
  resources. Its limited interpreter checked control handoff. The trace
  cannot establish how real streaming, timing or input feels.
- A two-channel PCM fixture with one silent side and full-scale samples on
  the other caught channel-specific peaks. A truncated file was rejected.
  A separate dialogue check rejected stale alignment for a different take.
  No conclusion about naturalness or final playback follows.

The private fixtures and media remain with their owners. No game input,
implementation or derived media accompanies these observations. For the
public portion run the catalogue command above, `python tooling/check_inventory.py`
and the [synthetic motion checks](../docs/workshop/PRODUCTION.md#animation-contacts).
Python 3.11.8 validated 57 records with the same restoration tool listed
above. The reviewed Windows catalogue SHA-256 was
`6b03f4a774f0c486627743e1c899cc644854fe09eff120063a86082bd8de0e84`.
The local checks also exercised 12 demonstrations, 49 synthetic unit tests
and 54 research archive hashes. Three deliberate catalogue faults failed
as expected, covering a missing guide, invalid anchor and repeated case.

## Reusable authoring tools

On 18 December 2026 the [production toolkit](../docs/workshop/TOOLS.md)
collected the portable parts of the III, Vice City and San Andreas asset
workflows. The original BSD notice stays in the animation converter.
The library has no supplied game inputs. Keep edition decisions and the
per-model edit that uses specific geometry indices outside these helpers.

On Windows x64 with Python 3.11.8 all 13 synthetic tests in the linked
guide passed. Running the planner for two targets with both photosculpture
and sound produced 12 pending rows. An original two-second mono 24 kHz
PCM16 tone paced at 0.9 with FFmpeg Rubber Band measured 2.2222 seconds.
The updated manifest discarded its earlier cues. The sample board exported
one job and applied two changes to a separate file. Voice generation was
limited to argument parsing and the sentence grouping fixture. No model
inference, native game or Blender rendering ran. A successful synthetic
rig or collision check does not validate any particular authored asset.

## December 2026 field results

**Question.** Which changes can be checked without redistributing the
game, and which require the original runtime? This 21 December follow-up
to Workshop revision `39d559c` distinguishes a new array test and model
readback from earlier Windows observations. The latter were reviewed as
records. No game, motion capture or audio bank was replayed for this return.

### Repeatable measurements

Use [the fixture](../docs/workshop/TOOLS.md#test-the-wall-before-scoring-the-view)
with Python 3.11.8 and NumPy 1.26.4. The importable helper is
`workshop/production/facade.py` in the rendering family. Its revision
digest and dependencies are in the [registry](../tooling/registry.json).
Run `python -m unittest tooling.source.workshop.production.test_production.Facade`
at the repository root. No other inputs are required for these cases.

- A duplicated UV triangle can preserve summed area while leaving half
  of an opening empty. The fixture rejects both full and partial overlaps.
- For a 6 by 6 image of alternating columns and its inverse, the three
  scales gave 36, 25 and 4 origins. A five-wide square contains three
  columns of one colour and two of the other, so the absolute difference
  is 255 divided by five. One excluded interior pixel left 21 valid
  two-wide origins and no five-wide origins.
- On permitted GTA III campus models, group triangles by connected window
  in object space. Supply the intended rectangle for each material. The
  offline readback passed 80 brick, 144 single, 24 paired and 10 upper
  openings per profile. Both profiles had the same model digest. This
  exercises two selections of one asset. Comparing independently computed
  wall V coordinates on the front wings to the stored values gave less
  than 0.00001 texel deviation. Comparing the decorative edges against
  the two measured bands is a separate test, described in
  [Liberty Campus](../docs/workshop/MAPPING.md#liberty-campus).
- A prior script expected a donor under its original directory name. Moving
  the installed bundle broke that import even though the exported files
  remained readable. Keep inspection independent of the authoring input
  tree. Check every source identity again before claiming a fresh rebuild.

### Prior observations and controls

| Target and question | Reported observation | Reproduction and limits |
| --- | --- | --- |
| GTA III, near and distant maps | An open fire escape switched to dark grating at distance. A road correction hid a separate reflective surface. | Follow [the street checks](../docs/workshop/MAPPING.md#keep-the-street-readable-at-distance) with rain and both travel directions. The audit counts describe one modified installation. |
| GTA III, vehicle response | A survey counted 3,993 used material slots across 52 car-class models. Fifty models mixed reflective and nonreflective slots. | Inventory used slots per atomic, then hold sun and paint fixed. A separate tank rotation clip came from a preview build. |
| GTA III and Vice City, actor selection | A pedestrian collection contained multiple pairs per archive. One wardrobe preview combined an incompatible model with a missing idle. | Reopen the [selected model and dictionary](../docs/workshop/PRODUCTION.md#sort-a-donor-archive-before-fitting) before repairing geometry. Inventory does not grant reuse rights. |
| GTA III, mission timing | A reported scripted interval took 8.47 seconds normally and 0.09 with skip. A separate bus trial staggered eight riders. | Compare [end state and contacts](../docs/workshop/PRODUCTION.md#compare-a-skip-with-natural-completion). Neither timing is a target for another mission. |
| GTA III, HUD and paging | Icon filtering affected a shadow. A separate pager trial kept the full text while changing its alert. | Inspect [native edges](../docs/workshop/PRODUCTION.md#isolate-a-lighting-or-hud-fault) and [bank neighbours](../docs/workshop/PRODUCTION.md#replace-one-sound-without-changing-its-neighbours). The alert was auditioned separately. |
| Windows profile selection | A module could read its switch before the profile was ready. A launcher reaching gameplay did not prove physical mouse control or audible radio. | Compare a cold restart, selected files, the binding and the actual action. Check each selectable game or expansion through the launcher. |

The examples describe authored reconstructions and earlier inspection or
capture results. They establish neither historical authenticity nor engine
compatibility beyond those observations. Private implementations, engine
builds, voice and reference material, game-derived files and captured
sessions are withheld. The public reproduction uses original synthetic
inputs. No external authoring program is needed for the array checks.

## Bedford Point camera and ground checks

22 December 2026. A GTA III classic PC study on Windows x64 compared
pre-release street photographs and film with a retail map and an authored
reconstruction. The [map guide](../docs/workshop/MAPPING.md#bedford-point)
describes the camera correction. The [review guide](../docs/workshop/PRODUCTION.md#review-a-changing-set-of-shots)
keeps different exposures, versions and staged events separate. Earlier
camera matches in Portland and Staunton were rejected when additional
street features contradicted them.

### Controls from the earlier street review

| Question | Check and observation | Remaining limit |
| --- | --- | --- |
| How many independent photographs are available? | Start with the archive, including unresolved rows. One review of 141 entries had 85 open records, 83 distinct views and 26 pairs at that stage. Check decoded pixels for exact copies before registering altered crops. | A different colour treatment, label or publication date can still refer to the same exposure. |
| Does an imported model establish the source of a change? | Compare the model and texture dictionary separately, then the active placement and distant model. An apparently different option sometimes matched retail in both files. | Matching bytes establish identity. Authorship and the date of the scene require separate evidence. |
| Why did a crane vanish during loading? | A replacement clump failed the streaming check. Reusing the same 204 triangles and texture coordinates inside a known working model structure yielded a visible crane in both profiles. | This isolates a useful workaround. It does not identify the failing structure field. |
| Can the shape of a small sculpture be measured? | Register the base centre and width. For a figure about 35 × 41 pixels across, the mean bidirectional distance between outer contours fell from 3.75 to 1.21 print pixels. Varying the threshold and base width gave 1.27 to 1.48. | Sunlit windows contaminated the evening mask. A silhouette cannot identify the subject or recover hidden depth. |
| Does a demonstrated event occur naturally? | Compare an intact car with the same car in a forced bumper damage state. Check a searchlight in a staged pass and the ordinary street separately. A direct message trigger also showed the lettering without playing the full mission. | The trials show appearance under controlled conditions. They do not measure event frequency, spawn rules or mission progression. |

### What the views constrain

- **Storefront location.** The elevated photograph and the low view
  under the steel arch fit the middle block of the retail map. The earlier
  elevated camera was about 55 horizontal map units away. The revised
  640 × 448 fit used 25 landmarks with independent horizontal and vertical
  weights. The median length of the weighted residual vectors was 2.31
  pixels. These landmarks were used in fitting. The second view checked
  the order of the openings and the onward street independently.
- **Overhead finish.** The underside already had downward-facing triangles.
  An offline trial added a dark backing and then crossed braces. On the
  same 13,633 pixels the standard deviation of per-pixel mean RGB rose
  from 6.43 to 15.41 against 20.21 in the reference. Mean absolute channel
  error also rose, from 16.96 to 21.13. A clearer pattern can increase
  pixel error. Neither trial recovered a historical material.
- **Sight line.** The film comparison mirrored the display only. In a
  separate 688 × 540 retail render at the fitted film camera, the visible
  part of model 1750 covered 248,592 pixels. A foreground block can hide
  pre-existing distant shapes. An open view gives little evidence about
  buildings behind the camera or the date of their removal.
- **Curb placement.** Sampling 63 rows along both inner edges gave the
  following median absolute horizontal errors across both sides. The
  camera and sample rows stayed fixed. The tapered proposal used the
  observed edges in its design, so its score measures fit to those samples.

| Divider in the comparison | Median error | Evidence |
| --- | ---: | --- |
| 20 units with a narrow western carriageway | 68.83 px | First offline trial |
| 10 units between equal carriageways | 22.56 px | Independently sourced layout selected for the map |
| Taper reaching 9 units at the near lamp | 4.92 px | Offline trial only |

### What the mounted map established

The two profiles used four 50-unit sections of classic model 1119 and one
20-unit section of 1107. Both use a 30-unit cross-section with 20 units
of asphalt and a five-unit walk at each edge. Adjacent inner walks account
for the ten-unit paved strip. The road and lamp meshes and corresponding
collision records matched retail in both profiles.

For these road pieces, divide local path coordinates by 16 and apply
placement scale, rotation and translation. Look for an external endpoint
on another instance within one unit on each axis. All ten vehicle ends
and twenty pedestrian ends had one mate each. All five vehicle nodes
were connected. The ten pedestrian nodes split four and six between
components of 19 and 326 nodes in the district graph. Repeating the test
with the source placements and stock path definitions reproduced the
west sidewalk loop. This was an undirected connectivity test.

On the tower approach, removing the planting bed left about 449 square
units of level apron. One box was removed from collision. All 306 mesh
faces and the other 11 boxes were retained. Across the eight-unit-wide
descent, a 19 × 89 grid inside the edges compared the new visible incline
with the existing collision plane. All 1,691 samples had coverage. The
largest vertical difference was 0.00895 map units. Each profile produced
19 native camera frames with zero reported position drift. Those frames
and the sampled heights leave live walking and driving untested.

### Reproduction and limits

The original review used local Python 3.11.8, NumPy 1.26.4 and SciPy
1.15.3 with permitted map data, an offline renderer and separate native
re3 captures. To check the distinction without game data, draw two
disjoint squares. Every vertex has degree two but a walk from one square
cannot reach the other. For the slope, sample a plane dropping four
units over eight horizontal units. A second plane shifted up 0.01 units
must give that same absolute gap everywhere they overlap. A missing
corner should fail coverage even when all other heights agree.

At Workshop revision `c4866a5`, the [restoration validator](../tooling/source/workshop/tools/gta3/valkyrie_restoration.py)
(`workshop/tools/gta3/valkyrie_restoration.py`, SHA-256
`88bb61eba7076cf5b9767c141b6ec825c533c7e370a07bf736fdb5bd4e77811c`)
checked the revised public records with Python 3.11.8. Use a fresh output
name for each run because the validator preserves existing reports. Run
`python valkyrie.py run valkyrie-restoration -- research/gta3-public-findings.json --root . --output work/bedford-report.json`
and `python tooling/check_inventory.py`. These validate the catalogue
and its links. They cannot authenticate the original camera, historical
textures or gameplay behavior. The [authoring references](../docs/workshop/CATALOG.md#authoring)
were consulted for scope. Dryxio's [Ariane](https://github.com/Dryxio/ariane/blob/1a99d14b24b24b7cac238f2afbea3571b92518fc/README.md)
and [GTA Scout](https://github.com/Dryxio/gta-scout/blob/499ab20f625a90ef2ef3dc67bffc17589f522d59/README.md)
were documentation checks only. [GTA Flow](https://github.com/Dryxio/gta-flow/blob/c3d9ad40c0facfbe7351a134ba3601e49be8d6be/README.md)
targets San Andreas and was skipped for these GTA III path checks.
Licensed images, captured frames, game files, local integrations and
review histories remain outside the public record.

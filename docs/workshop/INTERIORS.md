# Fit an interior to its building

[Map field guide](MAPPING.md#interior-fit) · [Asset discovery](EXAMPLES.md#change-a-map-or-traffic-route) · [Review sheet](#room-review-sheet)

A player who crosses the street, enters a shop and turns around should still
know which window faces the street, where the counter stands and how to get
out. A player looking at the counter should recognise the shop's equipment
at normal camera distance. Test those two things before adding more detail.

Use this method for a new room, a conversion, a repair or a room inherited
from an earlier version. Apply it separately to every address. It covers
continuous walk-ins, interiors loaded through a door, mission sets and
rooms shared by multiple entrances. For a filmed set, identify exactly
which views and actions it supports.

**Keep a blockout labelled as a blockout.** Flat boxes are useful for
trying distances, loading, triggers and collision. A finished room needs
evidence for the building fit, the visible assets, the light and the route
through the exported scene. A working trigger answers only the interaction
question.

## Start with the problem

| Symptom | First check | Evidence before sign-off |
| --- | --- | --- |
| The room could belong to any building | Place its plan over the occupied floor and its section through the street door | Door, exterior openings, roof and neighbouring spaces agree |
| Several rooms look like the same box | Hide props and compare views from the doorway, main activity and exit | The route, use and sightlines distinguish the rooms |
| Everything looks made of blocks | Compare one close, recognisable object with the supplied model and its materials | A fitted assembly with supports, working surfaces and detail at player scale |
| The textures look right in a viewer but wrong inside | Check the loaded dictionary, UV scale, material tint and vertex colours separately | Matched unlit, lit and in-game views of the same surface |
| Lamps look like floating squares | Inspect fixture geometry, mount, light source and lit surfaces | The lamp reads correctly from underneath, behind and across the room |
| The player fits but the camera jumps | Walk back while turning and aiming under the lowest obstruction | A repeatable route with camera, head and collision clearance |
| A port works in one profile | Resolve the active placement, model, textures, collision and script for each profile | Repeat with the change disabled, then reload the intended profile |

## Survey before drawing

1. **Identify the exact building.** Record the target game, edition, map
   revision, active overrides, shop or unit, storey and occupancy. Mark
   the public door and service door separately. Photograph the front,
   sides, rear and roof where available. Include nearby obstacles.
2. **Resolve what the game loads.** Follow the [running version](MAPPING.md#start-with-the-running-version)
   through placements, definitions, models, textures, collision and distant
   replacements. Inspect the geometry of every candidate. A name containing
   “interior” might describe an alley or a window display. Trace separate
   doors, stairwells, neighbouring shops and cutscene duplicates.
3. **Choose a local frame.** Put the origin at a measured threshold or an
   equally stable landmark. Record the outward direction, up axis, units,
   model pivots and complete transforms. Verify a second point off the
   door axis to catch a mirror or rotation error. Preserve original coordinates
   alongside any coordinates used to stage an isolated room.
4. **Separate evidence from proposals.** Mark each item measured, visible
   in a reference, inferred or newly designed. Give every reference a
   source, date or timestamp and viewpoint. One image constrains a silhouette
   much better than it constrains depth. Check a second view independently.
5. **Choose the comparison set.** Start with occupied interiors of the
   same game, district, era and use. Collect the view through the door, a
   close view of the principal activity, the reverse view and a lighting
   comparison. Establish material wear, trim heights, fixture density,
   furniture scale, colour range and how dark recesses become.

## Fit in plan and section

![A synthetic shop plan leaves a rear yard clear. A section checks the threshold, camera, hanging lamp and floor above.](interior-fit.svg)

The figure is an editable synthetic example. Its proportions illustrate
decisions and supply no game measurements.

### Draw the usable volume

Trace the **inside** face of the usable walls at each occupied height.
Deduct wall thickness, party walls, alleys, yards, lift shafts, service
voids, stairs and any independently occupied room. Follow stepped or
angled boundaries. Slice through the door, the deepest furnished point
and every level change. Mark floor build-up, sills, lintels, beams,
ceilings, balconies, the next floor and the roof. Include the thickness
of signs and light housings on both sides of a wall.

A bounding box helps find candidates. It encloses empty space over a yard,
under stairs and at a setback. Compare the transformed **faces and solid
volumes** against the available region. Checking just the corners misses
a wall that spans a concave notch. Check edge crossings, enclosed holes
and the volume between consecutive height slices. Inspect the render mesh
and collision independently. Record the worst intrusion with its position,
depth and owner. Preserve space around the public doorway for the leaf,
hinge, player, camera and two-way approach.

For a separate room, move a copy of the complete exported room back into
the building's coordinates for review. Align the entrance, then check
the remaining doors, windows and stairs without realigning to each one.
An exterior-to-room transform should round-trip the threshold and a second
landmark. A convenient staging altitude says nothing about fit. If only a
single doorway is known, label the unobserved depth as an assumption.

Use judgement where the façade is a painted approximation. Preserve the
established street rhythm and sightlines. Document a blind window, split
unit or deliberate scale cheat in the section, with the reason, affected
views and honest limits. If the fit fails, shorten a back room, move a
partition, reduce inventory or pick a more suitable site. Keep people,
stairs, counters and doors at believable scale. Resolve protrusions before
approving the shell.

### Try a failure that corner checks miss

On paper draw a 12 by 9 unit floor with its origin at the front left.
Reserve the rear notch from x 5 to 8 and y 6 to 9 for an open yard. The
outer rectangle has area 108 and only 99 units of floor remain. A stock
shelf from x 4 to 9 and y 7 to 8 has four corners on legal floor. It still
occupies three square units of the yard. Split it at the returns or move it
to a continuous wall. Then give the shop a ceiling at 3.2 and a beam with
underside at 2.4. A hanging fitting dropping 0.6 from that beam reaches
1.8 above the floor. Check its lowest point against the actual actor and
camera paths. These numbers belong only to this exercise.

## Break up a square room with purpose

**Keep the footprint the building supports.** A rectangular shop can feel
convincing. Repeating four uninterrupted walls, a centred door, a centred
aisle, matching rows of props and a uniformly bright ceiling makes very
different addresses feel interchangeable.

Work from the activity. Trace customer, occupant, staff, delivery and
mission routes before placing furniture. Mark where people turn, wait,
sit, reach, watch, take cover or pass each other. Decide what the public
can see immediately and what a turn should reveal.

| Existing constraint | Architectural response | Check from the player's view |
| --- | --- | --- |
| Deep narrow storefront | Recess the entrance behind a display, run sales along one wall and turn the counter toward the door | The player sees the service point and can turn back beside the queue |
| Wide rectangular room | Use a side bay, a short return wall or a group of booths to define smaller occupied areas | The far wall no longer reads as one empty strip |
| Rear alley, column or stair core | Wrap storage around it, leave a staff passage and use the reveal for shelving | The feature has thickness, support and a purpose on both sides |
| High ceiling | Expose a beam or soffit above service space, retain height over the busy route | Fixtures have mounts and the camera clears them on the return |
| Small home above a garage | Screen the bed from the entry, group wet services, put storage in a recess and orient seating to light | The wardrobe opens into usable standing space |
| Industrial bay | Keep the vehicle sweep clear, use structural bays and a glazed office or loading recess | Office access, shutter travel and the vehicle's turning path coexist |

Make two plausible plans for a disputed room. Compare the same entrance,
interaction and reverse cameras. Test one in **silhouette** with materials
and loose clutter hidden. A strong plan already gives the player a
foreground edge, a readable activity in the middle and a more distant
landmark or destination. Check the ceiling and floor plan together.
A change of finish can reinforce a real boundary. Avoid gratuitous
zigzags, random rotations, arbitrary steps, striped borders and glowing
trim used to hide an empty shell. Preserve straightforward rooms when
the building and reference call for them.

## Find real assemblies before modelling replacements

Search the target game first. Inspect suitable interiors, cutscene sets,
nearby businesses and related locations in other permitted sources.
For classic GTA work this can include III, Vice City, San Andreas and
Liberty City Stories where the relevant inputs and tools are available.
Record which game, version, archive, model, material and texture provide
each piece. Check permissions before using or distributing any material.

1. Inspect the actual geometry and dictionary together. Look inside large
   combined meshes for furniture, fittings and architectural modules.
   Inspect both sides, the underside, the silhouette and how each part
   attaches. A filename match or a texture thumbnail is a lead.
2. Prefer the intact assembly. Preserve the counter front, top, end panels,
   trim, register and fittings, or the lamp stem, mount, housing, shade,
   lens and any visible cable. Preserve meaningful local pivots. Separate
   unrelated pieces by connectivity, material and position, then verify
   against a view of the complete source.
3. Fit it to measured landmarks. Undo any transform already baked into
   the source before applying the new placement. Check scale against a
   door, a seat and a hand contact. Shorten a modular run at a joint.
   Avoid stretching stools, taps, light shades or printed graphics.
4. If a candidate fails, record the reason. Examples include an unusable
   angle, incompatible scale, unsupported material, the wrong period or
   missing permission. Author the missing shell, junction, trim or unique
   prop to the target's construction and texture language. Keep a record
   of which surfaces were retained, adapted and newly drawn.
5. Prove one complete, distinctive view before repeating the technique
   around the room. Include the fixture, its attachment, the supporting
   wall or furniture, nearby small objects and their lighting. Compare
   the source, fitted asset and exported result side by side.

### Worked example from a classic PC club

An early approach used invented strips, luminous patches and simplified
furniture. The useful change was to inspect each working group. A GTA III
frontage, upholstery, bottle racks and signs established locality. A Vice
City stage, curtains, suspended lights and small tables supplied recognisable
silhouettes. San Andreas counter fittings, stools, register and wall lights
completed the service area. The shell still needed custom junctions,
clearance, stairs and collision. Booths, a raised staff area and a separate
performance space broke up a largely rectangular plan.

For a shop, apply the same reasoning to the door display, till, product
shelving, stockroom and staff access. For an apartment, study the wardrobe,
wash area, seating, bedding and everyday clutter as groups. Carry over the
method and the target game's visual character. Choose props appropriate
to the new address.

## Follow the actual doors

Inventory the front, back, yard, kitchen, staff and mission entrances.
Draw them on the same plan. Give each one its own row, including a door
that remains locked or appears only during a shot.

| Question | What to identify |
| --- | --- |
| What is the player looking at? | Original frame, recess, threshold, separate leaf, handle, window, sign, lamps and visible surfaces on the far side |
| What can move? | Pivot and axis, opening direction, heading limits or slide vector, hinge or guide, door thickness and movement controller |
| What stops a person? | Independent collision on the building, leaf, steps, other room, invisible barriers and mission state |
| Who owns access? | Normal gameplay object, garage controller, script handle, temporary animated prop, security gate or transfer trigger |
| Who may pass, and when? | Staff, guard, player, escort or vehicle in ordinary play, cutscene, mission, failure, retry and reload |

Retain an existing door assembly when it fits. Check the original game
objects and the matching engine implementation first. Trace the model from
the placed world **and** the script's object table. A leaf may be created
at runtime even when no placement exists. Inspect the pivot in the model's
frame hierarchy, compare the actual collision shape with the visible mesh
and measure the closed gap on both sides. A door-shaped texture cannot
replace a working leaf.

### Choose the access behaviour

- **Continuous walk-in.** Preserve an open passage where supported. If
  it needs a moving leaf, give the building, frame and swept leaf separate
  collision and check both approaches. Keep the route clear when the door
  returns. A stock hinge or slider can be the right reference even if the
  opening is elsewhere.
- **Controlled door.** Keep the original object's handle and controller.
  Resolve each actor's standing point, the path through the opening and
  the condition that permits closing. Reserve space for an attendant to
  step back and for the player to stand outside the swing. A staff member
  passing through establishes staff access for that scene.
- **Transfer to a separate room.** Use a real door and a plausible recess.
  Match arrival position, facing, height and exit to that specific door.
  Check walking out through a second exit, failed streaming, cancellation
  and a return while an access rule has changed. A transfer can coexist
  with a moving leaf. Test each independently.
- **Scene-only or closed.** Preserve the designed restriction and visible
  depth. Check how a cinematic prop takes over, when the world object
  returns and whether collision, visibility and control recover after a
  skip. Check later missions before sealing an apparently unused corridor.

### Check the full swing and the next mission

In a classic PC III review the main script created a separate rear door.
Two early scenes hid the normal object while a cutscene used a different
animated model. A later mission changed the heading of the original
object. A standing script returned it when the area cleared. The front
entrance could pass its walking test while the new rear wall crossed the
later door's path.

The reviewed PC III script has SHA-256
`e4f809e770418842565c86d133edf88f42c85d61a4825d1322cd70c584d17e96`.
For a read-only check on that revision, start at file byte 22570.
The main script creates the object named `backdoor` and stores its handle
in global byte 52. Resolve the name against the target's object table and
definition file. Compare the visibility calls at bytes 208488 and 209237
with the animated `LUDOOR` object in between. Follow the same normal door
to the heading change at 373686 in `ASUKA1` and the return logic in
`ASUK_DR`. These offsets identify the reviewed script only.

The example hinge was at world x 891.00. At 90 degrees the collision box
reached x 892.103. A replacement wall occupied x 891.10 to 891.20 at
the same depth and height. This is a geometric conflict. No live mission
failure was reproduced during the document review. The previous positive
walking evidence covered the street entrance on a Windows x64 classic
re3 build with D3D9 through DXVK 3.1.1 at 1280 by 720. It did not cover
this rear route.

To reproduce the reasoning with permitted inputs, trace creation, all
reads and writes of the object handle, closest-object searches and cleanup.
In a matching re3 tree inspect the handlers for creating an object without
offset, changing visibility, attaching a cutscene animation, setting
heading, rotating, sliding and setting collision. Check the garage
controller separately. Read the resulting transform and collision state.
A command can return a completion flag in an obstruction branch without
achieving the requested pose.

Transform the full leaf and its collision about the **actual hinge** at
each scripted pose. For a slider sweep along the entire track. Include
intermediate movement and the closing path. Sampled poses alone can miss
a thin obstacle between frames. Use a continuous sweep or conservatively
bound the motion between samples for a clearance claim. Test the wall,
other leaf, jamb, handrail, actor path and camera at their real heights.
Check a guard handoff, a second actor leaving, a mission skip, a blocked
return and the later reuse of the door.

### Inspect the passage caps as well as the new wall

On the PC III Portland example, a short passage still ended in two
collision triangles. Four triangles of another building also covered
the opening visually. Cutting only the added wall would have left
both obstructions. Inspect the neighbouring building, the corridor
and the added room as separate placements, including their draw
indices. Two locally available versions ordered the six vertices of
the same visual panel differently. Match upper and lower vertices by
position and check their UVs before changing the lower edge.

For an offline check, read the exported model and collision again.
Subtract the hinge from the placed vertices. Bound the rotating leaf
by the largest corner radius on the swinging side, with space for
the short tail behind the hinge. In this example a conservative prism
in metres ran from (-0.034, -1.104, 0.148) to (1.104, 0.034, 2.229).
After the edit no added wall or room solid overlapped this prism.
The two neighbouring models cleared a narrower central probe. The
original head and jambs remain close enough to require a separate
check. This result covers geometry only. Actor movement and mission
playback remain open.

### Count visits separately from rooms

Group each campaign action by physical address, entrance, floor and
story state. Several entrances may lead to one space. Two businesses
can share an area number. A single objective coordinate can also be
reused for different scenes. Project the approach onto the installed
geometry before choosing which wall to open. Check the named surface
underfoot and the next surface overhead. A valid ground hit can be
a sloping driveway beneath a tower or an apron in front of a shed.

For a workshop visited before and after evacuation, keep a fixed view
of the work surface. Remove finished goods and stock on the machines
along with the staff. Keep a second view facing the loading lane.
For a moving shutter, compare the solid and visible lower edge at the
start, midpoint and end. A delayed ally spawn alone cannot stop a
player walking through the panel while it is still down.

## Separate shared mechanics from a port claim

Compare a complete sequence in layers. For each timed beat record the
visible action, the matching feature in the target game, the candidate
source and the evidence still missing. A marker, a scene, the shop menu,
the purchase rule and the voice track can each have a different origin.

For example, the reviewed [reLCS radar code](https://github.com/revcs/relcs/blob/90f42b7fddacae3f91f14b187b957bf976b00db1/src/core/Radar.cpp#L1118-L1153)
names hardware and clothing icons. Its [shop effect](https://github.com/revcs/relcs/blob/90f42b7fddacae3f91f14b187b957bf976b00db1/src/control/Script7.cpp#L321-L330)
registers a light. Its [clothing pickup](https://github.com/revcs/relcs/blob/90f42b7fddacae3f91f14b187b957bf976b00db1/src/control/Script7.cpp#L1254-L1264)
and [outfit commands](https://github.com/revcs/relcs/blob/90f42b7fddacae3f91f14b187b957bf976b00db1/src/control/Script4.cpp#L625-L645)
cover different parts of a wardrobe. Inspect the relevant build options,
script branches, text keys, inventory and save state to establish how they
work together. The cited revision was read as a reference. A visual
resemblance alone cannot establish that another project imported its code.

As a second check, align script text labels with the matching language
dictionary. In a reviewed local Stories script, the VIC4 objective sequence
includes a shop, a sponsored firearm, a car and a respray. The English
clothing labels describe a shirt icon and outfit availability at a home.
The clothing controls distinguish browse, apply and cancel. A bike
weight-shift instruction provides evidence for that input only. Pedalling
and a charged jump require separate evidence. For an adaptation, record
where the objective, weapon, price, location and unlock rule differ.

The local Stories script checked here has SHA-256
`2ab65c950b86f02078b56fbac10724c0bf90eb2329bddc7a480c98cc8a7a65d4`.
Search for `VIC4O1A`, `A_VIC4`, `VIC4_61`, `VIC4_62`, `BENZ_H1`,
`CLOTHA` and `HELP39` in the script and in the matching text tables.
Check control flow and the target's button mapping before treating the
text as an executed tutorial. Text by itself establishes no spoken line.

## Preserve material and lighting relationships

- Compare existing or adapted target textures first. Preserve texture
  coordinates (UVs), repeat scale, seams, normals, vertex colours, material
  groups, alpha masks, sidedness and filtering where applicable. Check labels,
  cloth, tile joints and grain at walking distance. Inspect mapped corners
  and cut faces. Rebuild a seam or trim piece where the source ends.
- Compare unlit textures, material tint, baked vertex light and renderer
  effects independently. Check the loaded dictionary for name collisions,
  missing rasters, substitutes and distant versions. A familiar image on a
  cube still has the silhouette of a cube.
- Locate each source at a physical fitting. Check the visible emitter,
  pool on a wall or floor, response on moving actors and any glow separately.
  Aim a directional source from its actual lens and verify the pool hits
  the intended surface. Check the reverse view for a floating glow.
- If a wall stays dark beside a bright lamp, inspect its vertex spacing
  before increasing intensity. Subdivide only where needed, preserve the
  texture layout and carry the gradient across seams. Check for leakage
  through the ceiling, a party wall and the exterior.
- Compare the same views at noon and night with a moving character. Check
  thresholds, daylight through windows, shadowed corners, dark clothing
  and reflective trim. Match weather, camera and renderer settings.
  Retain a neutral comparison before adding a colour grade.

### Inspect the whole fixture and the light around it

A repeated graphic can make different fixtures look like copies. In a PC
hardware store test, the busiest part of several cabinets was the same
image of crossed tools. Keep the drawer faces and the depth of the frame.
Try changing just one display panel to the existing pegboard finish, then
mount the original tools with their backs against it. Check the aisle at
eye level. The clerk, counter and entrance should still be easy to find.

Search by texture as a first pass. Look at the isolated object before
accepting the match. A workshop texture turned up on a discarded vehicle
door. The useful service unit included the screen, keyboard, support and
leads in a 158-triangle selection. Keep the small disconnected parts that
explain the object. Turn it around. A wall unit can be open at the back or
missing an end. Use its own opposite end where the fit allows, or keep it
against a wall. Check for reversed writing, coplanar faces and open seams.

For a dwelling, stand at the door and trace the view to the bed. A garment
rail can provide privacy if its feet leave room to walk around it. Align
the kitchen with the existing plumbing and keep working space in front of
the appliances. Look along the counter at tap, sink and cooker heights.
Carry the floor finish to the edge of the work area. From the bed check
that the wall meets the headboard and the desk chair can be pulled out.

A white tube on a ceiling can leave the wall below it uniformly dark.
Test the light on the receiving surface with the source out of frame.
A coarse wall may have vertices only at corners far from the light. On a
private copy, split long edges and interpolate UVs and vertex colours at
their midpoints. Preserve material boundaries. Compare the same camera
with and without local light. Check for a gradual pool on the wall,
contact at the feet of furniture and light leaking through a partition.

In one offline PC III and Vice City study, edge targets of about 35 cm on
floors and 59 cm elsewhere were useful starting points. A temporary grid
of 12 cells per metre sampled obstruction between surfaces and fittings.
Sample the centre and ends of a long tube. Keep transparent blinds outside
the solid grid, draw the street first and restore blend and depth states.
Measure triangle growth and cap the work per visit. These values depend
on the room and have no standing as original game settings.

Keep the camera position, aim, lens and output resolution fixed for the
comparison. Inspect all six cube faces per position as well as natural
views. A CPU panorama and an MSVC x64 D3D9 object compile can test layout
and compilation. Check actor lighting, streaming, frame time, collision
and camera motion separately in the target player.

### Give a room a local identity at the right resolution

Measure one comparable fixture at a time. In the PC San Andreas interior
archive the three `CJ_HOBBY_SHELF` variants in Zero's shop have local mesh
bounds about 0.59 m deep and 2.24 m tall. The narrow unit spans about
0.75 m and the wide units about 1.51 m. The third uses fewer, taller
openings. Inspect `MODEL_BOX1` separately. Several 128 × 128 package
faces give one short row the appearance of mixed stock. Check the
placement and transform before taking the local axes as world axes.

By comparison, the inspected OpenLCS PC `pm_phil_shopint` uses six
`pm_cardbox` and four `pm_gunbox` designs at 32 × 32 each in
`philgunshop`. The apartment `TonisAptInterior1` uses 32 × 32 surfaces
for the welcome mat and sink and 64 × 64 for dark wood in
`LDS_GEN_SAFEH`. Verify the local dictionary and any replacements.
These measurements describe particular installations. A similar shelf
in footage gives no proof of where its model came from.

- Match the visible pixel density on a box, its side and the price strip.
  Compare them at arm's length and across the room with the target filter.
  A small label can occupy part of a larger texture sheet.
- Give stock a reason to thin out. Leave a gap, face one package sideways
  or show the backing where the last item sold. Look along the aisle as
  well as straight at the rack. Check lips, supports and shadow under each
  tray. Keep the route and reverse camera clear.
- Give the room one original detail a player can read in passing. A shop
  joke can refer to an item actually sold at that counter. A ticket,
  sleeve and wall poster can connect parts of a home. Check whether the
  idea survives at gameplay distance with the player in front of it.
- Recheck the exported props with the room. Include decorative geometry
  when checking walking clearance, even when it has no collision.
  Verify any borrowed material in the dictionary of its placed model,
  then test both the normal and alternate world draw paths when available.

### Fit a recessed bay under an existing ceiling

Use the mounted PC model to compare the connected floor and ceiling
polygons at the same origin. A garage floor may share a model with a
dwelling. Exclude it from the room and check the wall at intermediate
heights. In the PC III warehouse one wall comes inward about 14 cm
above a seam at 1.74 m. A tall cupboard can clear the floor plan and
still protrude outside at its upper corners.

When moving an appliance within the model, inspect every use of its
material. On this warehouse the front loader and high vents share a
texture. Separate the eight low appliance triangles by position, keep
the vent faces and verify the resulting counts. Check the exposed end
of the cupboard from inside the recess and the contact between the
appliance and anything resting on it.

Check each beam against both support faces. Record the clear width
between posts and the height to the underside. Test a turn around
the post, an approach beside the open locker door and a return past
the table. Check for a stale solid in the old appliance position and
an interaction prompt through the return wall. Keep changes to a
separate visit's collision local to that visit. Test street access
again after unloading it.

### Establish which doorway the footage uses

Start before the fade. Save the district approach, the sign and relative
positions of the walking entrance and vehicle shutter, then the first
frame carrying the interior name. Check the original street placement
and the project entry trigger separately. A classic PC III warehouse
comparison showed the same courtyard entrance leading to markedly
different layouts. Matching that door establishes the intended address.
It cannot establish the interior model, its world coordinates or whether
a separate instance is used. Keep the unpaired approach frames beside
the interior comparison so a reader can verify the route.

### Compare apartments with different plans

Choose the question for each pair of cameras. For a clothing change,
look towards the storage from the main walk, stand at the outfit spot,
then turn back towards the seating. At a floor transition, include both
ends of the threshold. For a bedside detail, include the supporting
surface and whatever the player can reach from the bed. Label a close
match by activity separately from a repeat of the exact camera pose.
Keep a source timestamp next to each gameplay still. A character in
the shot is a valuable scale reference and can also obscure the floor.

For a local OpenLCS PC check, resolve the three safehouse definitions
in leedsbits.ide against their placements in leedsbits.ipl. Look for
nearby furniture in the island placement files too. Staunton has a
separate `iz_stSfHs_rugs` in commer.ipl. Shoreside has `iz_shsfhs_rug`
in suburb.ipl. Use their own dictionaries. Bring each placement into the
room's local coordinates with the inverse room transform. The Shoreside
room has a nonzero rotation, so subtracting positions alone misplaced
the rugs. Inspect the edges against the seats and the floor height.

An offline CPU review of these models showed three ways to organise
the floor. The Portland kitchen changes finish at a wide opening.
Staunton carries timber through to the cooking area. Shoreside meets
blue carpet at an opening from the hall. Follow an actual wall return
or an opening if changing floor material. Use a rug to group loose
seats on a continuous slab. Check the reverse camera before deciding.

The comparison used local archives and the installed map definitions.
Four Portland triangles referenced `gb_clothesbed01`, unresolved in the
inspected dictionary. Record such omissions, any constant lift to vertex
colours, missing glass and the lack of a street scene. These local views
do not establish live lighting, script behaviour or original console
appearance. Keep the rendered images and source artwork with the owner.

### Test the sign and the room from both sides

In a PC Vice City archive, a 64 by 256 masked image with two triangles
was lying flat. Looking only for upright models or filenames containing
"stand" missed it. Inspect the alpha channel and the local UV orientation.
An existing cutout can take a shop's own printed offer at hand height.
Look across the counter at the silhouette. High-contrast boxes visible
through the mask can obscure the joke. Move the stock along the same shelf
and check its outer edge. Keep any lettering below the counter lip when
the other side would show it backwards. Look from the operator's eye
height and from the incoming player's path.

In a PC III warehouse test, the floor changed finish in front of the bed
without a step, threshold or wall. Trace the original slab to its edges
in plan. Try one continuous finish first. A rug can sit on that floor.
A short backsplash can run between worktop and cupboard without carrying
tile around the corner or across the floor. Turn back towards the door
to inspect the junction of the interior and the street facade. Here the
ceiling ended on a diagonal about 36 cm short at one corner. Extending
only the wall finish left a strip of exterior plaster visible. Inspect
the shared vertices at floor, wall and ceiling together. Leave the door
opening and exterior collision intact.

These observations used local model and dictionary inspection, a CPU
camera comparison and an MSVC x64 D3D9 compile check. Confirm the masked
edge, depth order, moving camera and door traversal in the player.
Keep licensed images and private room layouts local.

### Review the existing art before adding a prop

In a local classic PC GTA III and Vice City interior study, isolating the
original store revealed a full bank of coloured tool cabinets behind a
replacement lining. Removing that lining recovered both the storage and
the colour on the far wall. Inspect a bare shell from the checkout as
well as the entrance before covering a surface. Count the fitted objects
separately from changes to the art on them.

1. Check the original texture dictionary with the model in view. For
   example, inspect the shop's existing adverts, packets, till face and
   drawer fronts at source resolution. Recover the actual print with
   its spacing, mask and wear. A redrawn font on an equally small
   bitmap can still look foreign to the game.
2. Inspect a whole sheet before cropping. On one 256 × 256 locker sheet
   the top quarter contains separate short doors. A full-height strip
   showed two doors and a second set of vents. Fit the lower door alone.
   Check the latch and hinge side from close up.
3. Look down the aisle at an angle. A shelf passing through an end panel
   obscured a line of lettering. Fit the existing panel clear of the lip
   and check that its back still meets the rack.
4. Sample an existing painted tag over both bare and dirty plaster. In
   the local III check, a hard alpha threshold lost the thin spray at
   the edges. Keep the original mask, depth-test the paint against
   furniture and check that transparent texels leave the wall visible.
   Restore the previous drawing state. Repeat after exiting the room.

For the comparison, render the original room, the fitted room and the
revision at the same camera height, heading and field of view. Repeat
at the counter and from the reverse side. The observations above used
local PC archives and offline renders. The OpenLCS examples above
informed the comparison. Native filtering, streaming under pressure and
transitions still need a player test. The art and implementation stay
with their owners.

### Test the room from the working side

Trace the activity from the operator, customer and entrance. A readable
keypad in the customer view can mean the entire register faces the wrong
way. Check where the drawer opens, where the operator stands, which edge
carries the lower row of keys and where a purchase can change hands.
The [OSHA checkout illustrations](https://www.osha.gov/sites/default/files/publications/OSHA3192.pdf#page=19)
show operator and customer positions. Use them as an activity reference.
Measure the actual game actor and counter separately.

A local classic PC III and Vice City study found that the stock shop
register occupied just 14 triangles within a much larger store mesh.
The bank camera model contained two distant assemblies. Visualise the
source groups separately. Inspect all vertices, UVs and material names
before choosing the connected set. Fit the camera by its mounting plate,
then check where the lens points. Keep the bracket, hinge and housing
together. A texture name alone identifies neither a complete assembly
nor its working direction.

In the same offline study, a warehouse bed had a collision box about
4.97 m long. Reducing the bedding alone would leave an invisible obstacle.
Compare box extents and seams with the walls before choosing the fit.
Check the new route past the foot of the bed with an actor radius, then
recheck the original building if the same model has another use. Confirm
appliance feet sit on the cabinet, table legs meet the floor or rug and
the smallest items stay inside the tabletop from the reverse view.

The comparisons used locally supplied PC models, placement records,
collision records and a fixed-light offline renderer. The tests covered
triangle groups, support heights and sampled routes. They did not verify
streaming, gameplay or dynamic lighting. No game files are included.

### Separate real shelves from their floor reflections

In a local classic PC Vice City store study, a double-sided island looked
roughly twice as tall as expected. Sorting vertices by height exposed two
matching sets on opposite sides of the floor. The 40 triangles above the
floor formed a complete sloping bin. Including its reflected geometry put
half the stock underground or lifted the bin above the floor.

1. Find the floor in the source model, before translating to the new room.
   Accept a triangle only when all three corners belong to the assembly.
   Check the caps, trim and base separately.
2. Follow the top edge of each slope. The print ran in opposite directions
   on the two faces. Set the vertical texture coordinate from height when
   fitting new artwork. Check the centre seam and both ends. One end had
   no inner skin, so a sign there read backwards from inside. Keep that
   end plain and put any lettering on the closed end.
3. For an open locker, include disconnected parts inside the same bounds.
   One example had 43 connected triangles plus six more for the separate
   pieces. Check the shelf and door from the hinge and from inside. Check
   the clear floor in front of the projecting door.
4. Compare a low island, a pair of opposed cabinets and a single wall unit
   from the same corner. A double cabinet against glass can trap a stocked
   face. A high island may hide the worker. Walk each available side, then
   compare the operator, threshold and reverse views.

The offline PC III and Vice City study used mounted model, texture and
collision records, a C++17 placement check and fixed-light panoramas. Each
of three alternatives was inspected from nine positions in each of two
rooms, with six directions per position. A sampled route with 0.32 m
clearance passed for all three. This verifies the sampled paths only.
Actor movement, camera avoidance, streaming and dynamic light still need
the target player. Local assets and implementation stay with their owner.

### Check what the reverse angle reveals

A doorway still can make a well-stocked shop look convincing while hiding
an important problem. Walk to the till and look back. An exterior texture
on the back of a pane can show its lettering reversed. Inspect the shop
front from inside and outside, including the recess, frame thickness,
window sill, threshold and sightline above the stock. Identify a static
street backdrop explicitly. It cannot establish a live view outdoors.

In a home, follow the floor finish from the door to the main activity.
A change of material can mark the edge of a small work area. Extending
that finish over the entire room can erase the distinction. Check how
many people the fixtures imply. A locker bank suggests a shared facility
where one locker and a bag can suggest a single tenant.

Check collision primitives individually. A classic PC III washer inspected
in the generic collision file had eight spheres and no solid triangles.
A triangle-only check could either reject that usable prop or let a route
pass through it. Transform sphere centres with the placed model, include
the radius and player clearance, and exclude shapes above head height.
Check staff standing space behind the counter separately from the customer
path. The latter can pass even if the worker spawns on the counter.

### Prove the whole floor and check the shutter from inside

A warehouse can have several identical painted bays and only one modelled
interior. Measure each opening at its own address. Start by transforming
the proposed room outline into street coordinates. Project the triangles
of the load-bearing floor onto the ground plane, take their union and
subtract that union from the outline. Repeat for the lowest overhead slab.
Report any uncovered area, even a strip along the return. Check intermediate
columns and obstructions separately. A high sloping roof and a painted
sill can establish space for an adaptation while leaving the floor height
unknown. State which height came from a neighbouring bay.

Try three passes with the ordinary renderer's back-face culling enabled.

1. Look at a stock leaf from outside, then behind it. A two-triangle
   shutter can disappear entirely when its normal points away from the
   player. Check the winding, pivot, travel direction and approach side.
   Check the model and collision at rest, halfway and at full clearance.
   Include the top of the moving leaf when measuring overhead space.
2. Follow every part of a donor fixture down to its support. In one PC
   interior a metal table used a dark material for its frame and a
   differently named door finish for its worktop. Selecting the frame
   alone left the merchandise suspended. Another material covered two
   amplifiers standing at different heights. Isolate complete connected
   parts, inspect the underside and check every supporting surface
   before placing a second object on it.
3. Keep the same lens on successive visits. Compare the permanent
   equipment, stock, contents of a work surface and the path used by
   staff. In an evacuation, account for where packed goods go. Recheck
   the later empty room and the reset after a failed visit. Include a
   case with optional inputs absent.

A useful offline check can feed the installed positions, material
groups and UVs through the same selection and placement routines used
by the player. Draw those triangles with the resulting collision boxes
and probe the walking routes. This can catch a missing tabletop or an
inverted panel. Streaming, texture lifetime, controller ownership and
pedestrian behaviour still require the game.

### Review artwork across the whole room

Make an inventory of decorative surfaces before placing another sign.
For each one record its purpose, source dictionary, atlas rectangle, pixel
dimensions, orientation, location and the cameras that see it. Check the
entrance, reverse, operator and seating views together. Two distinct
material names can still show the same picture. An exterior fascia can
already carry the venue name several times before a player comes inside.

* Count placements of each print. Compare the decoded pixels of the
  selected cells, including their dimensions. A sheet of three different
  posters is three choices. Tinting or flipping one print still counts
  as a repeat. Inspect those variants by eye alongside the pixel check.
* Keep one main identity sign. Give other displays jobs, such as a
  performance bill by a seat, a staff notice above an opening or a menu
  at the bar. Leave a wall clear when there is no suitable source.
  Repeated fire exits and directional notices can be essential.
* Check the visible aspect of the selected cell against the original
  mesh. Read the letters from the approach and the reverse. Correct
  sideways storage with UVs. Keep native resolution and the alpha mask.
  Reject a crop that includes the next cell, trims a word or turns neon
  into an opaque rectangle.
* Look for copies one level up. Three shelves of identical bottle groups
  still repeat even if each label is appropriate. Keep reserve stock, a
  partly used row and accessible serving glasses distinct. Any omitted
  content must also be absent in the fallback and walkthrough.

### Check the surface that actually changes

Use the high back and seat centre to establish where a chair faces.
Use the keypad and drawer for the register. A model pivot or the longest
edge of its bounding box can point anywhere. When removing an attached
tray, preserve the remaining mesh at its original scale and position.
Probe the vacated space against collision on every visit.

For moving lights, hold the camera still and compare two phases on the
floor itself. A point light that reaches actors may leave a prelit room
unchanged. Check pause, resume and the loop seam, then check actors and
the real room in the player separately. Record what the viewer simulates.

### Match a visible flight to the walk

Inspect the stair in place with nearby collision records loaded. A
visible stair can have empty collision while the adjoining room carries
the slope. In two classic PC interiors, the inclined pair of triangles
met the leading edges of the treads. A slope from the bare floor to the
back edge of the landing would leave feet below those edges.

Keep each visible tread and riser together with its own UVs. In a
carpeted example, they use different halves of one tile. Preserve the
shadow at the nosing. When narrowing the flight, adjust the repeat
across the width and inspect the cut ends of the rail. Clipping the
skirt and the upper post at the same plane can flatten the whole post.
Check the exposed side, below the rail, from the top and from the foot.

Sample each nosing after collision quantisation. Test a centre line and
two side paths in both directions. At low frame rates one stride may
cross both the toe and part of the slope. Check the actual first rise
separately so an otherwise walkable flight does not catch at its foot.

For a populated review, hold both camera and lights fixed while playing
the crowd motion. Then freeze the people and move the light. Check
hand clearance through the entire loop at the controls, including any
item already attached to a hand. Count the bodies, compare repeated
models in adjacent groups and preserve the route through them. State
which gestures have a matching runtime path and which are viewer only.

### Listen on both sides of the door

1. Follow the area's script emitters to their bank rows. Audition each one.
   A convincing exterior bass loop may contain very little sound above the
   low end. Identify the indoor source separately. Check the installed
   profile, the saved selection and any switch the player can change live.
   An entry in a station list alone does not establish that its recording
   is available. Keep local listening material out of public artifacts.
2. Locate the speaker faces, booth, patrons and doors in room coordinates.
   Walk past the stacks, turn around and listen at the bar. The stereo
   image should follow the camera. Keep the same playhead when the sound
   moves to the nearest doorway. Attenuate high frequencies through walls.
   Avoid doubling the existing script emitter. Restore its state on exit.
3. Measure attacks on the decoded audio. Count complete beats over a loop
   and check different sections for drift. For a steady pulse, multiply
   played sample frames by beats per loop and divide by loop length in
   frames. Use the actual attack times for an uneven groove. Drive performer
   poses and lamps from this clock. Preserve individual gesture offsets and
   let conversational motion keep its natural pace.
4. Give each exchange a plausible speaker and listener. Leave pauses, check
   that the words fit the action and make room for mission lines. Confirm
   the music and effects controls independently. Check pause, retry, a
   missing recording, a live switch and at least one full loop boundary.
5. In a browser review require a clear sound button. Verify signal in the
   output mix, then compare the direct and filtered views at equal volume.
   Label a through-door listening test separately from an exterior walk.
   Test the actual player independently, including device or context loss.

## Check the export and the walk

1. **Read back the delivered files.** Compare transformed bounds, triangle
   groups, draw indices, UVs, texture bindings, collision and placement
   against the editable scene. Check renamed dependencies, model IDs,
   area flags, visible and solid state, distant replacements and adjacent
   rooms. Verify which files won in the target profile.
2. **Exercise the actual route.** Follow the street approach, door,
   arrival, activity, turn and exit in both directions. Check support under
   the feet along each segment, headroom, step transitions, sloped surfaces,
   the door swing and camera orbit. Repeat facing walls, backing out, aiming
   and moving beside a companion. Test a blocked passage and a small gap in
   a synthetic floor to make sure the checks can fail.
3. **Test the activity.** Verify hands reach the counter or locker, props
   meet surfaces, staff can reach their side, seated feet meet the floor,
   and interaction markers work without trapping the camera. Include
   the busiest mission state, interruption, failure, retry and skip.
4. **Check transitions.** Revisit the street, neighbouring rooms and the
   opposite side of the door. Test every paired exit, shared model,
   inactive layer, save and reload where supported. Verify a stable return
   after the last frame. Check for duplicate props, stranded player,
   invisible collision, lost input or a light left on outside.
5. **Compare like with like.** Record the unmodified control, reference,
   proposed room and actual in-game result with matched cameras. Include
   exterior context, first impression, activity close-up, reverse route
   and night. Show unmatched views separately. A diagram, editor render,
   scripted camera and freely controlled gameplay each answer different
   questions. State which one was captured.

A floor probe can pass inside a room that extends beyond the street wall.
A player can walk under a pendant that catches the rotating camera. A
preview can have an extra closing wall for navigation. Keep these tests
independent. If a run hangs after recording movement, retain the movement
observation and record the failed exit.

## Review existing interiors

Inventory addresses by source generator, placement, area and profile.
Group repeated shells and identical prop arrangements for comparison.
Prioritise rooms built from visible primitives, repeated dimensions with
no survey, unexplained off-map staging, unresolved materials or untested
doors. Retain proven artwork and successful mission behaviour. Recheck
each instance at its actual site before extending a pass to a family.

For each inherited room, preserve the previous view, name the specific
failure, and choose the smallest corrective change. Replace a test that
requires one arbitrary width or a centred aisle with the measured footprint,
the actual route and the required clearances for that address. Keep the
negative cases. Repeat the affected comparisons when placement, camera,
geometry, lighting, renderer or profile changes.

## Room review sheet

Copy one sheet per address into the implementation owner's records. Link
evidence for each claim. Mark unknowns and restrictions explicitly.

~~~text
Address, floor, intended use and target profile
Build, renderer, active overrides and change-disabled control
Reference IDs, timestamps, view direction and known uncertainties
Measured building outline and floor section, coordinate frame and units
Door transforms, threshold, lintel, window and second landmark residuals
Each leaf | original model | controller | swing or slide | permitted users
Front and rear approaches, guard marks, cutscene swaps and later mission use
Exclusions, floor above and below, worst intrusion and proposed remedy
Arrival, activity, staff and return routes with minimum clearances
Two design options when disputed and reason for the selected layout
Asset group | source and rights | retained parts | edits or rejection reason
Original and exported appearance, texture scale, UVs, tint and lighting
Unresolved dependencies, placeholder list and approved design exceptions
Export readback, collision comparison, loaded files and control result
Matched daylight, night, reverse and moving camera evidence
Interaction, interruption, retry, return, save and reload results
Target-specific verdict, failed checks and next corrective action
~~~

Use **blockout** when proxy geometry still carries the appearance.
Use **art review** when the visible materials and assemblies are in place
but the measured fit or runtime remains unproven. Use **verified** only
for a stated scope with the required evidence. Record an inaccessible
test as pending. An untested profile inherits no verdict.

## Tools and evidence

- The [world tools](../VALKYRIE-TOOLING.md#valkyrie-world) include
  [world3d-index.py](../../tooling/source/workshop/deploy/world3d-index.py)
  and [world3d-bounds.py](../../tooling/source/workshop/deploy/world3d-bounds.py).
  Follow the [map guide](MAPPING.md#check-the-local-box-before-projecting-it)
  to check local bounds before comparing placed geometry.
- The [texture tools](../VALKYRIE-TOOLING.md#valkyrie-textures) include
  [world3d-texture-audit.py](../../tooling/source/workshop/deploy/world3d-texture-audit.py).
  Use the [wall test](TOOLS.md#test-the-wall-before-scoring-the-view)
  for UV and surface checks. See [model](../VALKYRIE-TOOLING.md#valkyrie-models)
  and [collision](../VALKYRIE-TOOLING.md#valkyrie-collision) support before conversion.
- Consult the [authoring references](CATALOG.md#authoring), including the
  [GTA Scout example](EXAMPLES.md#change-a-map-or-traffic-route). Record the
  actual entry ID, tool revision, input identity, units and command used.
  The examples establish a method. Verify tool support on the target.
- The club example is a retrospective of a private classic PC GTA III
  adaptation. No assets, executable, source art, private screenshots or
  implementation are included. The diagram and numeric exercise are
  original teaching examples. This review did not run a player.

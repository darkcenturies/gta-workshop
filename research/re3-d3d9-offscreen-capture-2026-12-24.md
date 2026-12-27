# Windowed re3 Direct3D 9 capture without taking the desktop

## Target

Windows x64 re3, Direct3D 9, windowed client. Two locally supplied engines
were hash-checked before launch:

| Role | SHA-256 |
| --- | --- |
| Stock classic re3 | `9679ad825f981ab718f5e1fc5e7e15be5f2e089cafc8a630190628b85baa9b80` |
| Later GTA III demo profile on the same host family | `c77caeaa40480121dad663456c8c5c222e747f4226322a84c9187818d969ce38` |

These hashes identify the tested binaries. They do not establish
compatibility with every re3 build, exclusive fullscreen, OpenGL, or
Vice City Direct3D 8. Refuse any executable that fails the approved hash
check or that the host has already quarantined.

## Question

How can a windowed re3 Direct3D 9 session be captured for comparison or
film work without switching desktops, activating the game, or covering
the owner's visible desktop?

## Method and evidence

The [production capture notes](../docs/workshop/PRODUCTION.md#capture-the-right-surface)
and [investigative film workflow](../docs/INVESTIGATIVE-FILM-WORKFLOW.md)
were consulted. The Vice City hidden pipeline in
[VICE-CITY-SSU.md](../docs/VICE-CITY-SSU.md) records a different renderer
and is not a substitute for this Direct3D 9 result.

Two public tools ran on extracted stills after capture:

- `valkyrie-rendering`, registry entry
  `workshop/tools/gta3/valkyrie_rendering.py`, SHA-256
  `2156dc9af06dd2a5ba1687325da891d4c5ce9ed5a9e8818deb1f82d44136b437`.
  Command: `python valkyrie.py run valkyrie-rendering`. The tool measured
  pixel differences between two unmatched Portland building stills and
  recorded the declared camera, scene, time and revision changes. It did
  not judge visual quality or historical authenticity.
- `workshop/production/measure.py`, SHA-256
  `45bd3fa6389b15223d059cf62a7fdb78ad02d655f227814c20da5f2f302cc85c`.
  Command: `python tooling/source/workshop/production/measure.py stills`.
  Marker distances on those unmatched stills were recorded as a check
  that the comparison inputs existed. They are not a registered camera
  fit.

`valkyrie-capture` was consulted for frame-integrity scope and was not
executed on the private takes. Dryxio capture tools were not required
for this Windows message-and-window question. CLEO validation does not
apply.

The private capture helper is withheld. The reusable method is:

1. Hash-check the executable. Keep a backup of the profile INI.
2. Temporarily set a windowed mode, for example 1440×1080, and skip
   movies if the profile would otherwise play them.
3. Start the process on the default desktop with
   `STARTUPINFO.wShowWindow = SW_SHOWNOACTIVATE`. Do not call
   `SwitchDesktop`, `SetForegroundWindow`, or visible `SendInput`.
4. As soon as the game window exists, move it off-screen with
   `SetWindowPos(..., HWND_BOTTOM, x, y, 0, 0, SWP_NOACTIVATE | SWP_NOSIZE)`.
   A tested off-screen origin was `(-3200, 0)`.
5. Capture with `PrintWindow(hwnd, hdc, 2)` (`PW_RENDERFULLCONTENT`).
   Read the full window rectangle, then crop to the client area using
   `GetClientRect` and `ClientToScreen`. A client-only device context
   kept the title bar and borders.
6. Drive menus and movement with `PostMessage` `WM_KEYDOWN` /
   `WM_KEYUP` and hardware scancodes from `MapVirtualKey`. Do not
   activate the window to type.
7. Restore the original INI, close the window, and delete scratch play
   folders even if capture fails.

Microsoft documents
[PrintWindow](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-printwindow),
[SetWindowPos](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowpos)
and
[STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow).

## Result

Observed failures:

- A secondary desktop created with `CreateDesktop` and used without
  `SwitchDesktop` did not give this Direct3D 9 re3 build a usable
  adapter. The process logged that native Direct3D 9 could not open a
  display adapter.
- Alternating `VK_RETURN` and `VK_ESCAPE` on the stock New Game menu
  started and then cancelled the game. The session stayed on the menu.
- Capturing the client rectangle from the window device context without
  converting client origin to window origin included the title bar.

Observed working path:

- The same windowed Direct3D 9 builds opened on the default desktop when
  started without activation and moved off-screen immediately.
- `PrintWindow` with flag 2 returned changing gameplay frames from those
  off-screen windows.
- Stock New Game advanced when only `VK_RETURN` was posted, then a
  visual gameplay check waited for HUD pixels before movement keys.
- Both tested profiles reached Portland street and building views.
  Temporary INI edits were restored after each take.

Inference: for this re3 Direct3D 9 host, hiding the window on the
interactive desktop is the workable unseen capture path. A separate
desktop is a failed experiment here, not a general Windows rule.

## Reproduction and limitations

A public reproduction can be done without game data: create a windowed
Direct3D or GDI test window, start it with `SW_SHOWNOACTIVATE`, move it
off-screen with `SWP_NOACTIVATE`, and confirm `PrintWindow(..., 2)`
returns the client pixels. Then repeat on a `CreateDesktop` desktop
without switching to it and record whether the renderer opens an
adapter.

The game takes used Python 3 with pywin32, NumPy, OpenCV and FFmpeg on
Windows. Captured frames, profile INIs, local paths, trailer edits and
the private helper stay outside this library. The visual HUD heuristic
used to detect gameplay is target-specific and is not a published
detector.

Skipped or untested:

- Exclusive fullscreen and borderless fullscreen
- OpenGL re3
- Other GPUs and DPI scales
- Long unattended takes and audio capture
- Vice City Direct3D 8, which already has a separate hidden pipeline
- Complete human review of a finished film

## Hidden rendering and Vulkan follow-up, 26 December 2026

A hidden window and a separate Windows desktop solve different problems.
Choose the surface before launching. Moving an already visible window can
flash on screen. When the visible desktop must stay untouched, use a host
that never shows its window or an isolated desktop with a verified backend.

| Windows x64 test at 1280 × 720 | Result |
| --- | --- |
| Native D3D9, hidden window on the default desktop | In-engine readback produced three noon and three night frames per run. |
| Native D3D9, separate desktop without switching | The same test executable failed at renderer open, returned 1 and produced no frames. |
| D3D9 through DXVK, separate desktop without switching | Six new frames, including individual illuminated office panes at night. The test process returned 0. |
| Production executable through DXVK, separate desktop | Loaded the translator, Vulkan loader and lighting module. A close request to its own game window yielded exit 0. This run checked startup and shutdown only. |

### Reproduce the comparison

1. Use a disposable session with a permitted classic PC import. Record the
   executable hash, window mode, camera and clock. Keep test captures separate
   from player files. For the native hidden run the test host created a hidden
   tool window with `WS_EX_NOACTIVATE`, suppressed foreground input and movies,
   advanced the simulation without focus, and read the camera raster directly.
   Abort if the window becomes visible or takes focus.
2. For isolation, create a desktop with `win32service.CreateDesktop` and retain
   its handle. Set `win32process.STARTUPINFO().lpDesktop` to the window station
   and desktop name, for example `WinSta0\CaptureTest`. Pass that structure to
   `win32process.CreateProcess`. Verify the game PID belongs to a window
   enumerated on that desktop. Never switch to it. Setting an extra attribute
   on Python's `subprocess.STARTUPINFO` failed to isolate an earlier run.
   See Microsoft's [startup structure](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow).
3. Test native D3D9 first. Record the loaded library and renderer error.
   The adapter-open message covers several initialization failures. It does
   not identify the failing API or prove the GPU is unavailable.
4. Where the host supports [DXVK](https://github.com/doitsujin/dxvk),
   repeat with its explicit Vulkan selection. This build selected DXVK by
   the executable basename `re3-vulkan.exe` and loaded
   `renderers/vulkan/d3d9.dll` relative to the session. A DLL beside the
   normal executable would miss that selection. Other hosts may differ.
   Verify the backend log, actual module paths, DXVK device and swap-chain
   records, and newly written frames. A log identifying a library alone
   cannot demonstrate rendering.
5. For a production smoke test, enumerate windows by desktop, process ID and
   game class. Post [WM_CLOSE](https://learn.microsoft.com/en-us/windows/win32/winmsg/wm-close)
   once, wait for the process handle and read its exit code. Stop using the
   window handle after closing. A timeout is a test failure. Record any
   controller termination separately because it can generate a launcher
   error that looks like a game crash.

### Evidence and limits

The comparison used Python 3.11, pywin32 311, an RTX 5070 and driver 621.47.
[DXVK 3.1.1](https://github.com/doitsujin/dxvk/releases/tag/v3.1.1)
was supplied locally. This is a Windows compatibility observation.
Repeat on the target GPU before relying on it.

| Input | SHA-256 |
| --- | --- |
| Scene test host | `ba083073970a37e62203f8637f80a4d3a2daf629748c62f46526a9bb6434c9fe` |
| Production host | `5bc6baf366f6df61df12007b6a07647ca3f0957383888db36ed369749838a51e` |
| DXVK x64 D3D9 library | `c126316f7478eaff1ad8087702eda5930f2400187b9c8b3592219c34f6632780` |

The lighting check used the same view at 12:27 and 01:27. Compare each
legacy light strip separately from the replacement panes. Otherwise a
brighter image can hide two overlapping light sources. With native D3D9,
the old strip averaged 49 before replacement and 11 after replacement
on an 8-bit RGB mean scale. Disabling the replacement restored 48.
The Vulkan night view also showed distinct panes without that strip.
These samples establish neither whole-city coverage nor renderer parity.
The private harness, game frames and binaries stay with their owners.

### Check individual rooms across frames

A follow-up on Windows x64, classic GTA III PC data and a windowed re3 D3D9
test host used 1280 × 720 render-target captures. A fixed camera alone
initially showed the wrong neighbourhood. The player was still at the
mission start. Requesting the scene around the camera before capture brought
the intended building into view. Check the streamed model and camera
coordinates as well as the player position. A successful exit cannot verify
the shot.

1. With locally supplied data, select a repeating facade, for example
   model 334 in Hepburn Heights. Check a daylight and night view from the
   same camera. Inspect both halves of a sash window. One trial gave the
   halves different lamp colours. Assigning the whole opening one room
   identity removed the split while retaining the glass detail.
2. Check repeated UVs on other walls and floors. One UV selection on this
   model also hit two adjacent faces and a higher floor. A placement and a
   UV pair alone do not identify a unique apartment.
3. For an animated light, record a sequence with fixed exposure settings
   and sample a lit pane, the wall and a neighbouring room. In six frames
   spaced four render frames apart, the blue channel at one pane varied
   from 106 to 123. A wall sample stayed at RGB (18, 23, 27) and a nearby
   room stayed at (208, 170, 128). These are local 8-bit observations,
   not calibration targets. The sample can show isolation but is too short
   to establish the frequency of the effect.

The comparison used Python 3.11 and Pillow. For example, from a directory
of locally captured PPM frames, replace the coordinates with the three
points in the view under examination.

```python
from pathlib import Path
from PIL import Image

for frame in sorted(Path(".").glob("glass-*.ppm")):
    with Image.open(frame) as image:
        print(frame.name, [image.getpixel(p) for p in
                           [(635, 335), (715, 335), (644, 629)]])
```

Only the method and measurements are shared. The licensed scenes and
private test harness remain local. These checks do not establish coverage
of other buildings, distant models or other renderers.

### Check lit glass against the window frames

For classic GTA III PC, aim from (312, -1260, 74) at (240, -1328, 89)
at 21:30. Stream the scene before capturing. In a 1280 x 720 D3D9
capture through DXVK 3.1.1 on an unswitched desktop, some bright squares
crossed the vertical posts and horizontal rails of the dark tower.

1. Inspect both the detailed and distant texture using local data. Plot
   mean brightness by column and by row to find likely frame lines. Check
   the peaks against the image because reflections can also produce peaks.
2. Draw every eligible rectangle over the texture. Check the first and
   last column and each floor separately. A uniform step can accumulate
   enough error to cross a post. The tower in this view had ten bays
   and unequal heights between rails. Splitting the run at the centre
   post and measuring each row kept the new rectangles inside the glass.
3. Check that no rectangle includes a frame coordinate. Repeat the
   original night capture and inspect the corner at an angle. Move back
   for another view. Matching masks alone cannot establish that the same
   rooms stay lit through a model switch. Check that in motion.

### Compare flat lighting with a lit glass texture

Repeat the tower shot above with the same room selection, clock, camera,
frame size and renderer. Save both render targets before cropping. If the
sky changes between builds, compare the same panes and avoid attributing
differences in sky colour to the window material.

A paired capture with classic PC data and DXVK 3.1.1 showed a flat patch
of colour hiding the dividing bars in the neighbouring building. A second
texture derived from the diffuse in the same UV space retained those bars.
Use a point sample for the room identifier and a filtered sample for the
lit texture. This keeps interpolation from blending adjacent room numbers.
Partial blinds and shading around the edges are artistic choices.

For an offline check, compare the source pixels before and after generation,
check for zero alpha outside the openings, and measure the brightness range
inside each pane. A local pass covered 128 layouts and 753 openings. A
nonzero range alone cannot establish that the frames are aligned. Inspect
the angled corner and a second building with visible crossbars at full
resolution. Check mirrored geometry separately if water uses its own pass.

### Test the last column and uneven rows

In the tower view, inspect the top illuminated pane immediately left of the
corner. At 1280 by 720 its bright region on scanline 184 ran from x = 806
to 822, against a post around x = 823. Rounding each column origin from a
12.6 texel pitch on a 128-unit tile moved the region to x = 801 through
817. Use the same placement calculation for the room IDs and lit texture.
Measure both margins. A rectangle can avoid the centre of each post and
still sit visibly off-centre.

For a second failure case, stream the Portland block beside Callahan Bridge
and aim from (925, -908, 36) at (1000, -980, 34) at 23:00. Inspect the
texture named `skyrbrown256128` on locally supplied PC data. Its eight
columns split into groups of two, four and two. The six rows in the middle
group do not share the outer sill heights. Check all 48 openings on the
diffuse before enabling occupancy. A test of transparent pixels outside a
mask will pass even if the mask itself spans two windows and a wall.

### Verify the desktop and the selected backend independently

On a second Windows x64 test, querying a foreign thread desktop returned
access denied. A reliable check in this environment was to launch a small
probe first. The probe checked its own thread desktop name, created an
invisible static window, and exited. The controller used
`EnumDesktopWindows` on the retained desktop handle and matched the
window PID. It also checked that the input desktop had a different name
before and during the run. Only after that check passed did it start
the game with the same explicit startup desktop. It matched the window
against the game process or a session child and never switched desktops.

Native D3D9 again reported an adapter-open failure. In the isolated
session, the same player bytes under the supported DXVK basename produced
1280 × 720 frames and clean exits for two distinct profiles. Verify the
session-specific backend log, fresh render-target capture and process
result together. A stale renderer error file from a prior attempt remained
after a successful run. Check file timestamps and collect each run separately.

A separate issue arose with profiles that regenerate a disposable asset
mount. Pre-creating the renderer folder made the mount unrecognizable.
Adding the library after preparation also failed when regeneration cleared
it. Leave the mount inventory intact. For a test build, resolve a trusted
renderer from a stable location outside the disposable mount. Record that
change explicitly. Such a run cannot verify the unmodified binary's
renderer lookup.

For lighting comparisons, also check which binary actually owns each pass.
One host embedded the reflected scene shader while a module supplied the
direct view. Rebuilding the module alone left the previous reflection
program in the executable. Compare both against the corresponding generated
bytecode, then check those surfaces in a water-facing shot. Matching binary
content alone cannot prove visual parity.

### Check a moving fog wake and a projected vehicle silhouette

On 26 December 2026 a Windows x64 re3 test host rendered the GTA III
Kuruma on Callahan Bridge at 04:21 in fog. A depth test at the projected
midpoint of a lamp ray enlarged the foreground car silhouette over the road
ahead. In a separate Direct3D 9 depth test, adding a foreground rectangle
changed one 8-bit channel just outside it from 92 to 86. Ending the visible
ray at scene depth and removing the midpoint test kept that sample at 92
in both runs. The bridge captures also lost the enlarged silhouette.
This does not establish shadowing behind an off-camera light blocker.

For a motion comparison, follow the road links with normal steering,
accelerator and brake inputs. Holding the accelerator alone drove the test
car into the barrier. Record vehicle position, camera position, FOV, clock,
weather and simulation time on every frame. Repeat with only the wake
switched off. Check the log before comparing images. Here the two runs
covered about 95 metres at 1280 × 720, with 240 frames at a fixed 30 Hz.
Positions and FOV matched at recorded precision. Elapsed times differed
by at most one millisecond. These historical captures used hidden native
D3D9 readback. They did not verify an isolated desktop or real-time FPS.

The offline comparison used Python 3.11 and Workshop revision
`4c6ed4b`, tool `valkyrie-rendering`, source SHA-256
`2156dc9af06dd2a5ba1687325da891d4c5ce9ed5a9e8818deb1f82d44136b437`.
Supply locally permitted frames and [matching metadata](../docs/VALKYRIE-DEVELOPMENT-TOOLS.md#valkyrie-rendering)
with a Boolean `wake` field. Repeat this command with the corresponding
paths for each pair.

```powershell
python -B valkyrie.py run valkyrie-rendering -- off/drive-090.ppm on/drive-090.ppm --reference-meta off/090.json --candidate-meta on/090.json --allow-condition wake --pixel-threshold 8 --output report090.json
```

The fraction of pixels changing by more than eight levels in any channel
was 0.43% at rest, 13.22% after three seconds of acceleration and 0.39%
at 7.5 seconds after the car had stopped. At three seconds the PPM input
SHA-256 prefixes were `0161c0496761` (off) and `dd5b2e196c63` (on).
Moving litter and background animation can also change pixels. Inspect
normal-colour motion around both rear corners, the lane centre and the
sky before interpreting a difference image. The metric alone cannot
verify believable airflow. Licensed frames, test controller and private
renderer code stay with the local implementation.

### Verify a hidden session from startup through exit

For a Windows x64 re3 Direct3D 9 check on 26 December 2026, a Python
3.11 probe created a window on a new unswitched desktop. Enumeration
on that desktop found the probe and then the renderer child PID. The
input desktop stayed unchanged. The system D3D9 library loaded, but the
game exited with code 1 before a gameplay frame. Do not infer the
underlying graphics error from that exit code alone.

When a hidden session on the input desktop is permitted, check the
verification entry point before using it. In this build the test branch
suppressed window display, focus requests, cursor changes and error dialogs.
It created a non-activating tool window and checked visibility in the
game loop. The external monitor started the test session suspended with
the initial show state hidden, then resumed it and checked top-level
windows by PID against visibility and foreground state until exit. A
launcher can spawn a child, so monitor the actual rendering process.

The same production player and graphics module ran from hard links in
a separate test folder. With native D3D9, 1,990 external checks detected
no visible or foreground game window. The engine reported 402 gameplay
frames, 5.51 units of movement and a fresh 1280 × 720 capture. Polling
alone can miss brief transitions. This run checked startup and movement
on foot. The scripted drive above used a dedicated test host.

### Check airflow above the roof and beside other actors

An outdoor camera can lose fog for reasons unrelated to actor motion.
In the tested re3 source the timecycle raises fog reduction for a running
cutscene, a steep downward view or a sheltered player. Check the actual
camera's shelter separately. Capture the world's ambient light before
drawing actors and check that nested shadow views restore the same view
and weather settings. Compare the same camera with the driver on foot,
in a car and outside the shot. Preserve intentional scripted weather.

To distinguish a moving solid from a pair of trails, put a second moving
vehicle in the adjacent lane and a second runner on foot. Record a roadside
view of the windshield and roof as well as a chase view. Hold simulation
time, weather and camera transforms fixed across replays. Disable only
actor input to the airflow calculation. Record AI positions too. Small
path differences, litter and streaming can change unrelated pixels.

In a native D3D9 test, the car's collision spheres supplied the moving
boundary of a local 3D pressure solve. Sample vertical velocity above
the highest roof sphere and horizontal velocity beside the doors at rest
and at several speeds. With a 1/3 metre cell and a 30 Hz update, a probe
about 20 cm above the roof measured zero upward speed at rest and about
1.5 m/s at 15 m/s forward speed. These are outputs of one simplified
solver. The collision boundary omits fine mirror and window geometry.
The [DrivAer wind tunnel study](https://www.mdpi.com/1996-1073/13/2/320)
offers qualitative checks for roof, pillar, side and rear flows. It does
not validate these game velocities or the chosen visibility of the mist.

Treat high clouds separately. Check the maximum third coordinate in
each flight path against the renderer's cloud base in both clear and
overcast conditions. A local mist test cannot demonstrate displacement
of a distant cloud layer.

## Separate fire illumination from sprite glow

On 26 December 2026 a local GTA III PC re3 Windows x64 Release test
used Direct3D 9 through DXVK 3.1.1 on an unswitched desktop. The test
executable had SHA-256
`4cb4bebac64ff254e8e9c8447f7b3517c4def2c3a68f783b30dec4d3f7d1980b`.
The question was whether a fire lights nearby surfaces and whether the
light disappears after removal.

With a fixed camera on Callahan Bridge at 01:20, capture the same 1280 by
720 view before ignition, during a scripted fire and after extinction.
Keep the samples clear of the projected flame and smoke. Use a distant
patch as a control. The following are rounded mean red channel values
in 12 by 12 pixel squares, with coordinates measured from the top left.

| Sample centre | Before | Burning | After |
| --- | ---: | ---: | ---: |
| Road (490, 466) | 101 | 147 | 101 |
| Wall (804, 220) | 74 | 116 | 73 |
| Pedestrian torso (354, 223) | 90 | 124 | 91 |
| Distant control (110, 179) | 25 | 26 | 26 |

The nearby road and wall brightened and returned within one level of
baseline. Treat the moving torso as a secondary check. An additional
run with the lighting effect disabled kept the wall near 33. Compare
within each run because changing the renderer settings also changes the
baseline.

The comparison used Python 3.11.8 and Workshop revision `29de5ac`,
entry `workshop/tools/gta3/valkyrie_rendering.py`, SHA-256
`2156dc9af06dd2a5ba1687325da891d4c5ce9ed5a9e8818deb1f82d44136b437`.
Run with locally captured PPM frames and matching metadata. The two
game times were 11.978 and 12.887 seconds.

```powershell
python -B valkyrie.py run valkyrie-rendering -- street-50.ppm street-200.ppm --reference-meta 50.json --candidate-meta 200.json --allow-condition time_s --pixel-threshold 10
```

The whole-frame result of 62.12% changed pixels included motion and other
effects. It cannot establish the extent of the light. Check the patches
and inspect the images separately. For silhouette comparisons, the
[US Marine Corps demonstration photograph](https://www.mcrdpi.marines.mil/Photos/igphoto/2000807182/)
shows a narrow pale jet opening into uneven orange lobes, while the
[pool fire side views in figure 3](https://www.researchgate.net/figure/Side-view-of-the-pool-fire-at-different-times-a-initial-fuel-layer-thickness-15-cm_fig3_362783758)
show changing height over a broad base. Exposure and fuel differ, so these
images cannot supply calibrated game colours.

This was a local diagnostic. Native Direct3D 9, photometric accuracy and
other scenes remain unverified by this comparison. Game captures, assets,
test binaries and private implementation are withheld.

## Match hidden gameplay reports to the right session

On 26 December 2026 two successive GTA III PC re3 Windows x64 Release
launches used separate unswitched desktops and a shared disposable cache.
The Direct3D 9 renderer ran through DXVK 3.1.1 at 1280 by 720.
The player SHA-256 was
`139a93c134d8465c4e75119e3ab035f2d382095c1cb4e85283e97c49d8aead9b`.

Both processes exited successfully. A recursive result search with one
second of timestamp tolerance picked up the previous profile's report too.
Match the PID recorded in the report to the renderer child observed on
the isolated desktop. Check freshness as well because PIDs can be reused.
Read the graphics status beside that report. In this case the two reports
had opposite graphics settings and the correct pairings matched both
profiles. Repeat the check on a second launch with the same cache.

For motion review, record the test binary's identity separately. A capture
build with scripted camera and controller input had SHA-256
`bd5f96fd7f620dfd46fcd390e3d2ec75ce6e147b6e1b653db4576b58722ef5ac`.
Capture consecutive P6 frames from the render target before presentation
and record the game clock. A 5.204 s test with the first 0.4 s omitted
yielded 145 frames sampled at 30 Hz. The sample rate describes the
recording, not a performance benchmark.

With local inputs, extract zero-based frames 10 and 80 from the first
take. Keep the revision, bridge view, clock setting and renderer fixed
in the metadata. Specify the sample times in seconds as 10/30 and 80/30.
Run the same rendering entry and hash as above, here at Workshop
`3fceb6f` with Python 3.11.8. For the edited silent recording, check
the decoded frame count with FFprobe 9.0.1.

```powershell
python -B valkyrie.py run valkyrie-rendering -- jet10.ppm jet80.ppm --reference-meta jet10.json --candidate-meta jet80.json --allow-condition time_s --pixel-threshold 10
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=codec_name,width,height,nb_read_frames,avg_frame_rate,duration -of default=nw=1 PixelGFX-Fire.mp4
```

The two frames differed above threshold at 41.77% of pixels, including
motion. The four trimmed takes decoded to 574 frames in 19.133 s.
The audio checks in `valkyrie-capture` were unsuitable for this silent
recording. Inspect each take visually and verify the uninstrumented player
separately. Native D3D9 adapter behaviour remains outside this run.
Game imagery, local binaries and implementation are withheld.

## Matched flight capture

For an aircraft wake comparison, follow the scheduled aircraft with a test
camera and seek its native path clock once. Advance at the normal logical
rate. Keep the clock, cloud cover, wind, camera offsets and warmup identical
in both passes. Suppress the actor contribution to weather in one pass.
Leave cloud rendering enabled in both.

On a Windows x64 re3 test host using D3D9 through DXVK, four takes ran on
separate unswitched desktops. A hidden probe confirmed desktop assignment
before each launch. Each renderer window remained hidden and outside the
foreground during monitoring. The capture host SHA-256 was
`c5f8ac64cafc9d74d6c9535e19f2956ac3c24b00df3f8dd1896f68deeab49aa6`.

Sample positions against simulation time before using a velocity field for
wake strength. The scheduled prop aircraft travelled about 3.9 world units
in 0.4 seconds. Its reported speed converted with the jet path factor was
only about 0.01 units per second. Inspect the loaded mesh, too. Lamp
markers alone cannot distinguish full wings from a clipped replacement.

At 15 captured frames per second, each jet take contained 168 frames and
each prop take contained 111. Aircraft and camera coordinates agreed to
two decimal places across the paired takes at all 28 jet and 19 prop
checkpoints. The side-by-side export decoded to 279 frames in 18.6 seconds.
This verifies camera and path alignment at those checkpoints. It does
not measure real circulation or certify other aircraft or renderer paths.
No game frames, model data or private implementation are distributed.

## Distinguishing emitter placement from light and airflow failures

On Windows x64, hidden D3D9 captures through DXVK exposed three independent
failure modes. Use the existing isolated capture procedure and a disposable
test profile. Keep the simulation clock, camera and environment fixed.

* For a scripted fire, log the requested size as well as the resolved
  particle radius. The burning vehicle on the starting bridge requested
  zero size. That selected a visible default particle but produced no light
  when passed directly to a strength check. Compare the road and barrier
  outside the sprite. They darkened independently of the visible fire.
  Resolving the default for illumination restored both surfaces.
* For a vehicle, inspect which atomic the damage system actually renders.
  A bent panel can be raised at one corner while its hinge is shut. Check
  the intact, smashed, rotating and detached states from opposite sides.
  The body collision proxy can remain over an exposed engine. Compare
  the live panel triangles and the engine surface separately. A rear-engine
  sample also exposed an incorrect assumption that ignition belongs near
  the front lights. Verify smoke and ignition against the same attachment.
* For a stationary burnout, sample all four wheel states and longitudinal
  chassis speed in the same frame. The two driven wheels reported slip
  while the measured forward component stayed near 0.0013 in game units.
  A wake derived only from translation misses this case. Include spin and
  contact position, then release the pedals and check that previously
  emitted smoke continues to drift independently.

Each take ran on a separate unswitched desktop with hidden window and
foreground checks throughout. These checks cover representative effects
and camera angles. They cannot establish fluid accuracy or coverage of
every replacement vehicle. No game assets or captures are included.

## Comparing a latched panel with an open flow path

Keep the source vehicle, engine damage time, weather and camera constant.
Record one pass with the original panel and one with its damaged atomic.
For each, start latched, raise the hinge through its full range, then
detach the panel. Inspect both sides, including a view where the rising
flame crosses the top of a wall against the sky.

In an isolated Windows x64 re3 D3D9 test through DXVK, the same vehicle
reported a zero opening angle with either mesh latched. The damaged mesh
had both a raised crease and a shortened forward rim. An emitter chosen
from the highest vertex put flames near the windscreen despite a visible
front opening. In a matched rerun, comparing longitudinal cross sections
of the intact and active rims kept the source at the open edge. Switching
seams every few frames had left old particles hanging above an intact
panel. A stationary source with moving gas avoided that failure.

Watch the top of the flame as the background changes. In the first night
pass it ended abruptly along the distant barrier silhouette. The repeat
pass used a tapered strip with depth per row after the weather composite.
The tip continued into the sky while the nearer bonnet still hid the base.
Changing both mesh and pass order together means this comparison cannot
attribute the improvement to either change alone.

Check the cool edge of a jet during firing and after release. A coloured
layer below accumulated additive fire lost its tint in daylight. Compositing
the attenuating layer over the luminous edge retained it. Treat colour as
an art choice. A colour change alone gives no evidence that the gas follows
the opening or remains attached during motion.

For related examples see the [NVIDIA fluid rendering chapter](https://developer.nvidia.com/gpugems/gpugems3/part-v-physics-simulation/chapter-30-real-time-simulation-and-rendering-3d-fluids),
especially figures 30-4, 30-5 and 30-14, and [Valve's smoke examples](https://www.counter-strike.net/cs2).
These are comparison references. The tests above do not reproduce or
validate either game simulation.

### Separate a moving outlet from a moving source

In a follow-up Windows x64 re3 D3D9 test through DXVK, the latched,
lifting, fully raised and missing states were recorded from the same
camera. Checking only the endpoints missed a sideways shift during the
lift. Record the ignition point in chassis coordinates on each frame,
including the transition between damaged and missing geometry. In three
instrumented 1280 by 720 takes, each with 152 samples, the corrected point
was constant to five decimal places. The visible exit could still move.

Compare both sides and a high view. The side view hid a line where a
textured sheet was nearly edge-on. The high view revealed evenly spaced
bright spots when too few flow paths were sampled. Track the underside
of the visible panel and check the first opening along each path. A fixed
origin alone does not establish that the full width of a flame clears a
folded surface. These observations cover one vehicle and one scripted
sequence.

For smoke, compare one isolated puff with a sustained stream and its
decay. A multicolour sprite drawn additively over each puff produced
white patches and visible circles in a daylight capture. Using its colour
as an input to smoke scattering preserved the depth and noise of the
cloud. Check saturation separately. Strong colour can hide the surface
being inspected. Game textures and capture instrumentation stay with the
owner.

### Test the width of the fire and the depth of the smoke

In another 1280 by 720 DXVK capture, distributing source samples by
triangle area kept the fire spread across the engine when the cover came
off. Compare the same samples in vehicle coordinates at every opening
angle. Trace the free edge as the panel lifts. A centreline can clear the
edge while the textured triangles still cross the panel. Clip the complete
triangles against the panel in local coordinates and check interior points
in the resulting fragments. A sample test can detect penetration but cannot
prove every point clear. Include the folded damage mesh and both side views.

Keep steam, grey smoke, ignition and the first few seconds of burning in
one continuous take. Frame the plume against both a wall and the sky.
A hard edge that followed the distant parapet survived a change to the
depth clear value check. Drawing nearby smoke after the weather composite
removed the edge in the same scene. Retain the opaque depth test for the
ray and check a foreground obstruction too. A crop that excludes the
skyline can hide this failure.

### Separate the ignition flash from sustained combustion

Use the engine clock to schedule a single burst on the transition into
burning. In a vehicle test the damage tick and fire manager both visited
the same vehicle. Key the transition to the vehicle instance and keep the
same clock while its bonnet changes pose. Count ember births over elapsed
time so a missed draw catches up and a second camera does not duplicate
them. Test repeated visits, a clock wrap, a reused instance and 30, 60,
165 and 240 Hz. Sample smoke from the hot openings and compare its rise
and colour during ignition, after the flash and after extinction.

A white vertex colour alone did not make an amber texture look white.
Compare a fixed crop of the same exposed engine at 1280 by 720 under
D3D9 through DXVK. Count pixels with red above 243, green above 239
and blue above 218 in decoded 8-bit frames. In one 30 fps comparison,
the median over frames 76 to 111 went from 12 to 9,588 after changing
the shape and compensating for the native palette in the core. Inspect
the orange edges, nearby paint and smoke separately. The count cannot
distinguish a luminous core from a blown-out background and is not a
temperature measurement.

### Verify rising distortion independently of the flame

In a 1280 by 720 Windows x64 re3 scene through D3D9 and DXVK, three
different errors produced superficially similar stripes. Clipping a flame
to the projection of a hinged panel left straight vertical cuts even above
the highest edge. Limiting the exclusion to the sheet let the tip curl
back over it. In a separate pool-fire test, applying an outlet's nonzero
texture offset to a free flame made its bottom row bright. The resulting
straight edge moved with each particle. Starting the free flame at zero
emission removed those edges. Check an overhead view as well. A projected
width offset towards the eye can cancel the apparent rise and collapse the
flame to a line.

For heat shimmer, see the rising front-buffer samples in the
[gta-reversed San Andreas post-effects reference](https://github.com/gta-reversed/gta-reversed-modern/blob/master/source/game_sa/PostEffects.cpp).
An adaptation tested here used local regions and retained scene depth.
Read the same render target immediately before and after refraction, ahead
of the interface. Independent runs change the fire, traffic and exposure.
Pair the two images by frame number and compare a straight skyline behind
the flame with the outline of a nearer car. During a bridge test, the
background shifted while the foreground roof remained sharply outlined.
In the first of 65 paired frames, 73,490 pixels differed by more than
three levels in at least one 8-bit RGB channel. This establishes that the
pass changed the image. It cannot establish physical accuracy or exclude
edge bleeding. The capture included a burning wreck before the intended
test started. Gate the recording on the selected fire's ignition, not the
first hot region visible anywhere. Keep raw captures and game data local.

### Check the transition from a confined flame to a free plume

In a second 1280 by 720 DXVK capture on the same bridge, triggering on
the selected ignition yielded 96 paired frames. The small wedges across
the closed cover were present before refraction. Fading the hidden route
at small clearances cleaned up the seam. Applying the same width
restriction all the way down to the engine instead produced narrow,
parallel columns as the cover lifted. Limit that turn to the outlet and
check the width below a half-raised panel from the side.

For local buoyancy, the [GPU Gems 3 fluid simulation chapter](https://developer.nvidia.com/gpugems/gpugems3/part-v-physics-simulation/chapter-30-real-time-simulation-and-rendering-3d-fluids)
describes velocity advection and pressure projection. When an existing
cloud renderer already integrates ambient velocity, advect the thermal
field through the combined flow and pass only the additional thermal
motion to smoke. Otherwise crosswind can move one puff twice.

A standalone C++17 check injected heat for 24 steps at 30 Hz with a
positive horizontal background velocity. Temperature was higher at a
downwind sample than at the corresponding upwind sample 0.7 m above
the source. Vertical velocity was positive there. Check interpolation
against the previous time step, remove the source and verify cooling,
then clear the field to check for stale state after a reload. This
checks direction and continuity. It does not validate physical scale,
global conservation or interactions between distant local volumes.

### Check whether moving air reaches the visible flame

A time-varying velocity field can still produce a nearly static flame
when each frame redraws the entire flame from the current outlet.
In an isolated bridge capture a panel opened over a burning engine.
The root moved correctly, but there was little indication of the
path taken by the hotter material higher up.

1. Supply steady heat in still air. After warm-up, sample horizontal
   velocity above the source over several seconds. A change of sign
   in a controlled turbulent test checks that the column can roll.
   Also check continuity from the previous simulation tick.
2. Repeat a fixed camera sequence at normal speed. Track the root,
   the detached tips and the smoke above them separately. When the
   outlet turns, previously released material should keep moving.
3. Watch the highest edge of a raised panel. Many nearby paths can
   converge there and make a bright ball even with correct depth.
   Compare the same camera with no cover. A useful control is to
   reduce energy only on the overlapping routes.
4. Sample the leading edge and centre of a puff. A velocity difference
   can widen the puff while reducing its opacity. Check that young soot
   still connects to the flame and that background wind is applied once.

This tests visual transport. It does not measure a fuel burn rate or
validate a physical model of combustion.

### Separate a leaking compartment from a drifting puff

Use a side view and a second run from above, with the same damage clock.
Check the first second of steam. Sampling one weighted gap at a time
can appear plausible in a single frame and still alternate sides in
motion. Project the live exit paths into sectors. Retain a traced point
in each occupied sector, since averaging opposite exits can put a new
source inside a solid panel. Keep near-field smoke with the opening and
let released smoke travel independently.

For a cabin comparison, repeat a stationary car shot with the doors
closed and then open one partially, open it fully, open the opposite
door and finally remove the windscreen. Record the visible mesh, actual
door angle, relative air velocity and the accumulated cabin value. A
cracked pane can still seal an opening. A model without rear doors
should not acquire holes simply because it has no rear door frames.

The [passenger car airflow study by Mathai and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7775778/)
illustrates why opening placement matters for ventilation. Its airflow
patterns are specific to its geometry and conditions. In a separate
gameplay comparison, a simple mixed reservoir gave a value of 0.685
with the doors closed and 0.147 with both front doors open just before
windscreen removal. These are unitless visual controls. They cannot be
interpreted as measured concentrations or ventilation rates.

### Check the full volume against a roof and follow a continuous outlet

In a GTA III PC re3 test at 1280 by 720 with DXVK, hiding the centre
of a smoke volume under the roof did not contain it. A radius of 0.53 m
with 0.26 m of clearance left up to 0.27 m of support beyond the height
limit. Depth testing cannot remove the part already between the roof
and the viewer. Check a sealed car from above and from window height.
Sample opaque overhead triangles in vehicle space and fit the radius
as well as the centre below the lowest nearby ceiling. A finite set of
samples is only an approximation near curved glass or unusual trim.

Repeat at steady engine damage. One test released successive groups
every 208 ms. The resulting gaps were much clearer in motion than in
stills. Continuous sampling at fixed travel times kept the root occupied
while optical density, colour and velocity travelled away. In a separate
30, 60 and 120 Hz regression, a constant input filled all stations and
a shutoff cleared the root before it cleared the last station. Use the
same source material for the enclosed haze and escaping smoke. Change
the concentration with ventilation and compare through the open door
as well as through tinted glass.

For the exhaust check, keep the same camera and record idle, a throttle
step and shutdown. Observe the actual pipe mouth rather than the centre
of the rear bumper. Group native calls by vehicle and outlet so paired
pipes remain separate and throttle-dependent batches cannot pulse the
whole plume. The [IEA AMF Task 61 report](https://iea-amf.com/app/webroot/files/file/Annex%20Reports/AMF_Task_61_Final%20Report.pdf#page=75)
discusses dilution in the near wake. The game uses visually tuned values.

## Testing a grid visible through cloud

On Windows x64 re3 through Vulkan (DXVK), crossing lines in a low cloud
layer were visible in the raw frames even with actor wakes disabled.
A separate fine diagonal pattern was most apparent around the moving
wingtips. Check both the world-space texture period and the screen-space
sample pattern before blaming the encoder or the aircraft.

A useful regression is to freeze time, disable actor contributions and move
the camera sideways by the suspected texture period. Measure the sum of
squared differences between horizontal gradients of the two views. Divide
by the mean of the same measure for two nearby offsets. A low ratio means
the pattern matches unusually well at that distance. For a 128 by 128 GPU
readback, three starting points, gradients eight pixels wide and offsets
of 30, 39 and 48 world units, the ratio at 39 went from 0.640 to 0.961
after changing how the scales and channels were combined and how the volume
was sampled. This is a regression for that scene. It does not show that
all repetition is gone at every scale.

Repeat the flight with the same weather, camera and trajectory. Compare
the jet with wakes disabled, then enabled, then a smaller prop aircraft.
The capture host SHA-256 was
`ce8201f902349ef1b6860f09c577c65c1743a15a648647c1b6daa5d68dbb944c`.
All six takes ran hidden on unswitched desktops. Paired camera and aircraft
positions agreed to two decimals at 75 checkpoints. The comparison decoded
to 447 frames at 15 fps. A trial with fully randomised sample offsets
replaced the fine stripes with visible grain. Small offsets for short ray
intervals reduced that grain. Inspect the moving highlights as well as a
still frame. The extra samples near the deck were not GPU-timed.

## Distinguishing a painted wake from cloud displacement

A fixed view of a turning aircraft can reveal bands that a camera following
the aircraft obscures. Repeat the path with actor flow disabled and enabled.
Keep the cloud seed, time, viewpoint and sampling rate fixed. A third pass
through uniform material is a useful diagnostic. A volume-preserving
rotation of a uniform field should leave it uniform. A bright line in that
case suggests a source of colour or density in the wake calculation.

In a Windows x64 re3 D3D9 capture through DXVK, distinct parallel bright
bands disappeared after replacing an added rim and centre thinning with
transport of the existing cloud field. On bends, share one boundary
between consecutive wake sections to avoid counting the same slice twice.
Check opposite vertical velocities inside and outside each wingtip and
estimate the area change by tracing two nearby perpendicular offsets.
These are local checks on a prescribed flow. They do not prove global
conservation after interpolation, clipping or overlapping wakes.

The instrumented capture host SHA-256 was
`e359084c3c1a40ba9afba7b33546299bb3bd51174863d77cace973ee21fb1a69`.
Hidden recordings on unswitched desktops used the native jet and prop
routes at 960 by 540. Camera and aircraft coordinates matched to two
decimals at 67 checkpoints across three before/after pairs and at 20
more checkpoints for the stationary control pair. The comparison decoded
to 399 frames at 15 fps. Movement was easiest to see against textured
clouds after the aircraft passed. The wake remained subtle in the chase
view. The 39-unit repetition check above gave a ratio of 1.007.

For near smoke, repeat a stationary plume test at a wall with open sky
behind it. A sharp cut exactly along the skyline can come from applying
the full background fog distance to foreground smoke. Keep opaque depth
for ray termination and apply atmospheric attenuation at the plume range.
In a bridge test, drawing the plume after weather and before bloom removed
the discontinuity where the wall ended.

### Separating wind from aircraft wakes

On a Windows x64 re3 test host with Direct3D 9 through DXVK (SHA-256
`6a32c43f48abefba60d7eae3cdda756fa04202108f4137256404fd5c99489241`),
record the native scheduled flight twice at fixed time of day. Advance
simulation time at 30 Hz and capture every other tick after 24 warm-up
ticks. Keep the aircraft visible in both passes. Suppress the moving actor
feed to the weather renderer for the control. Preserve the wind, time
step, weather, camera and flight path. Compare the logged positions,
camera and wind before interpreting frame differences.

Use a chase camera to inspect near-wing motion and a stationary camera
to see whether a disturbance stays in the air after the aircraft passes.
The test here used 120 frames per pass at 1280 by 720. Compare frames
before the aircraft enters as a noise control. A small whole-scene
difference can come from unrelated scene animation. A difference image
amplifies motion and must be labelled separately from the original view.
Holding time of day fixed can reveal a cloud animation incorrectly tied
to clock time. Freeze simulation time separately to check pause behavior.

Check the horizon from inside the volume as well as from street level.
A horizon strip drawn after the cloud backdrop can overwrite it. Resolve
the same cloud integral over sky and opaque depth after the strip. Include
a close opaque depth fixture to catch background leakage onto the subject.

## Verify the extracted player and the update path separately

On GTA III PC with a 64-bit re3 player and D3D9 through DXVK 3.1.1,
the archive passed CRC and per-file SHA-256 checks. The updater still
rejected an optional engine feature because its folder contained only
instructions for supplying personal data. We reproduced the rejection
with the updater's local inspection step before writing an installation.

* Keep rejecting ordinary mods that ship only notes. For an engine feature,
  verify its exact embedded registration and mapped instructions. Test that
  the package cannot supply the personal library and that an update into
  a separate folder preserves a fixture library byte for byte.
* Run the actual updater against a disposable install. Compare the output
  with the manifest, then inspect differences in settings as text. Here
  only line endings changed. Resolve each extracted Windows shortcut with
  IShellLink::Resolve and check its executable and arguments after relocation.
* Check the first captured frame dimensions against the reference before
  timing every profile. A 960 by 540 run verified movement and menu input
  but could not establish a timing result against a 2560 by 1440 reference.

The local update and preservation tests passed. Online delivery was outside
this test. Private build inputs, logs and game data remain with the owner.

### Preserve evidence before an extracted player starts

On Windows x64, a GTA III re3 verification run passed its initial file
checks and failed later when real-time protection quarantined the player.
The temporary extraction and its manifest were removed together. The
surviving job log identified the build and archive, but could not establish
which other files differed from a previous candidate.

* Before starting the player, keep the source revisions, tool inputs,
  compiled hashes, archive digest and per-file manifest in a local record
  outside the temporary directory. Label it with the run and attempt.
  Keep the private record separate from the downloadable package.
* Correlate timestamps in one time zone. Microsoft documents
  [Defender events](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus)
  for detection (1116) and action (1117). Check the resource and action
  result. Neither a nearby cloud update nor the last successful profile
  establishes the cause of the alert.
* Stop testing on detection and retain quarantine for security review.
  Before export, scan the final package and compare all expected digests
  with the pre-launch record. Local fixture checks rejected changes to
  the player, archive, installer companion, manifest and checksums.
* Compare the newest player with recorded gameplay against the failed
  run. The latest archived ZIP may predate a tested installation. Match
  the executable and loaded modules by hash, then compare the source
  revisions separately. A matching source tree alone cannot establish
  which bytes ran.
* Give the compiler a fresh include directory containing only verified
  headers. Stage the same bytes whose hashes were checked and record the
  resolved dependencies after downloads. Offline fixtures rejected an
  altered header and kept unrelated cache files out of the include path.

The original alert remains unresolved. No game files, local paths or
security logs are included here.

### Separate the verification controller from the player

An optimized build can still include automatic input, mission shortcuts and
frame capture. Make automation an explicit build target. Keep its temporary
installation separate from the player and bind each report to the executable
hash that produced it. Require the source record, compiler record and package
layout to agree on the target. Reject a renamed test package during update.
Check runtime consumers before excluding symbol data or other dependencies.

In a source-only check, the ordinary engine tree omitted the controller and
slot driver. The test tree contained both. Verify gameplay again using the
actual distribution package after clearance. A separate test process cannot
prove that the player starts or loads a save.

For an independently compiled HUD or menu, record the module's source
revision alongside the engine revision. Compare the generated inputs as well
as the repository diff. A resource script can point at a changed texture
even when the C++ file is identical. In a Windows packaging check the two
interface modules had their own resource inputs, while the radar strip
entered the archive separately. Verify all three against the final archive.
The engine digest alone cannot identify which interface a player received.

### Check what players see in a combined build

Compare the shortcuts and player notes in the final ZIP with the base
build’s launch list. In a Windows x64 GTA III package, an optional pack
added a shortcut absent from that list. Keep the shared introduction in
one place and describe optional shortcuts alongside their packs. A source
patch that matches the introduction can break packaging after a prose edit.

Check file roles before telling players what they can remove. In the same
archive, all 112 files ending in `.patch` matched paths and SHA-256 values
in the asset recipes. The menu texture recipe combined ranges from the
original game with bytes from a packaged file. These files supply data at
launch. Source patches used during a build have a different role. This was
an archive inspection without a renderer or gameplay test.

For a player guide correction, identify the text file copied into the ZIP
and check whether optional packs modify it during assembly. Compare the
result with the actual shortcuts. In a documentation-only packaging check,
the archive contained 1,931 entries. Reading and hashing every member
confirmed that only the root player guide changed. Regenerate the file
manifest and archive checksum even when every executable is unchanged.

### Verify a change to the installed asset layout

Separate the archive inventory, the loose files created by setup and the
loader's private cache. A loader can keep its native plugin paths in the
cache while the package has a dedicated engine directory. Compare every
reconstructed file with the old output digest after importing from the same
clean game. Repeat setup, check that existing output timestamps stay put
and remove one generated texture from the disposable copy to test repair.
When unpacking adjacent sound edits, use each sample's own offset, length
and rate from the bank index. Verify the whole bank after reassembly.

In a Windows x64 GTA III check, a new archive had no loose patch files.
The compiled import module produced 136 matching asset digests, including
95 loose mod files. Two sound banks matched after importing 34 WAVs.
Offline profile preparation and migration from the earlier folder layout
passed with synthetic personal files. The updater needed to recognize the
old layout when reading the previous installation and validate the new
layout on the incoming side. These checks did not run the D3D9 renderer,
establish gameplay or authorize distribution. Assets and private build
records remain with their owner.

### Verify a two-file download

When the only downloads are a player ZIP and an updater, place the
per-file inventory inside the ZIP. Leave the inventory out of its own
file list. Publish its digest in the release notes so an updater can
compare a local installation without fetching the archive. Check the
archive against the [release asset digest](https://docs.github.com/en/rest/releases/assets#get-a-release-asset)
before reading the inventory. Then validate the inventory against the
published digest and include its own file in the extraction checks.

A Windows fixture with a simulated release feed detected an altered
installed executable, refused a missing or incorrect digest and fetched
only the ZIP during an update. These checks cover integrity relative to
the feed. They do not authenticate the publisher independently of the
release account or verify gameplay.

### Prove that a Story save survives process exit

A slot file can survive an update and still fail to load. On GTA III PC
with a 64-bit re3 verification player and D3D9 through DXVK 3.1.1, test
each checkpoint twice on an isolated desktop. Use an empty disposable
profile. Keep saves, personal paths and game scripts outside the repository.

1. Start a new Story. Confirm the save routine refuses to write during a
   streamed mission. A script running in the mission buffer cannot safely
   resume from the main script alone.
2. Advance to a known success handler in the matching mission script. Wait
   for cleanup and check that the mission flag is clear. Use the normal PC
   slot writer. Record the mission key, completed count, cash, slot size,
   SHA-256 and process identity. Exit completely.
3. Relaunch the same player and choose the saved slot through the frontend
   load state. Require a different process and fresh controllable gameplay.
   Compare the restored values and the file digest. With auxiliary progress
   files, check their identity separately. Never infer that side missions
   resume correctly from a matching file hash alone.

The local verification build restored three separate early Story slots
with matching mission keys, counters, cash and slot hashes. This exercised
the actual save and load routines. Accelerating the objectives means this
test cannot establish normal mission completion, campaign balance or late
game compatibility. The private test controller and assets stay with the
owner. In build automation, retain the result report separately from any
local save data and require fresh evidence for each packaged player.

## Wet streets, discharge timing and a live launcher

Checked with a Windows x64 re3 GTA III build using D3D9 through DXVK,
an unswitched desktop, the hidden verification controller and Shader
Model 3 material passes. Keep the weather camera, timing, audio tap and
synthetic basin harness out of the player.

* Resolve both the shortcut target and the loaded module in the running
  child. Match the cache against the active package manifest. Two folders
  may have the same shortcuts and different players. A settings lookup
  relative to the executable can miss a per-profile configuration.
* Compare dry and rainy views with the same camera. Inspect material
  capture order as well as roughness. Cars submitted after the opaque
  pass can completely miss the wet response. Check cloth independently
  of paint. See [wet material references](https://seblagarde.wordpress.com/2012/12/10/observe-rainy-world/)
  and [dynamic rain](https://seblagarde.wordpress.com/2013/01/03/water-drop-2b-dynamic-rain-and-its-effects/).
* Test water transport with two basins separated by a known sill. Supply
  only the upper basin and disable evaporation at closed boundaries.
  Compare ground elevation plus depth, limit total outgoing flux to the
  available volume, then apply transfers together. Check the first lower
  basin inflow against sill height, conservation under wheel displacement,
  and zero motion at paused time. A local height field cannot represent
  both the road deck and the water below a bridge in one cell.
* Log one world position and a stable channel seed for a flash and its
  return stroke. Verify the bolt against opaque depth and record the
  simulation timestamps of the flash and the audio source starting.
  For example, 588 m at 343 m/s gives about 1.71 s. Allow one simulation
  tick. Check that the sound still arrives if rain ends during that delay.
  A muted test mixer can report a playing source at zero gain. Check
  source gain and sampled audio separately. See [NOAA on branching](https://www.noaa.gov/jetstream/lightning/how-lightning-is-created/jetstream-max-lightning-process-keeping-in-step)
  and [NWS on thunder](https://www.weather.gov/safety/lightning-science-thunder).

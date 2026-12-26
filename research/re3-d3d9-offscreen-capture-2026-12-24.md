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

## Verify cold loads separately from startup and write errors

On 26 December 2026 a Windows x64 Release re3 test for classic GTA III PC
used hidden windows on unswitched desktops and Direct3D 9 through DXVK
3.1.1 at 1280 by 720. The unmodified player identified in the preceding
section reached gameplay in four profiles. The save exercise needed a
separate diagnostic player with SHA-256
`692fabbc3681d6d7f4db2df23d2fe12562b5ed742f20432b7217e0e3bc4678b3`.
A movement report alone cannot verify persistence. In particular, a
reload flag in this report described weapon handling.

For a reproducible check on a permitted build, use disposable profile
directories and the same slot number in each. Record each renderer PID.
Attempt a save while a thread is executing streamed mission code. Check
that the request fails before it opens the slot. Allow the mission to
finish, give the player a distinct cash amount and call the native save
routine. Exit and truncate a copy in a second slot by 16 bytes. Start
a new process, inspect both menu entries, load the first one, verify the
amount, change it and overwrite. Exit and load again in a third process.
Compare the other profiles' slot hashes after every process.

Two campaign profiles and a one-job script passed this sequence. The test
advanced each script to its completion logic and used the native loading
screen. It did not play through either job or operate the save menu by
hand. All three damaged copies were marked corrupt while the good slots
loaded. The campaign files measured 201,820 bytes each and the one-job
file measured 201,824 bytes. Each aligned payload totalled 201,728 bytes.
The shorter script needed one more length-prefixed padding record. A fixed whole-file size check
would reject one of these valid slots.

With Workshop `89942b0` and Python 3.11, read the outer little-endian
lengths, check the cumulative payload and checksum, then supply a local
[block contract](../docs/VALKYRIE-DEVELOPMENT-TOOLS.md#valkyrie-saves).
For zero-based records 1, 2, 7, 8 and 11, use the inner data after both
length words. Independent expected lengths were 1,566, 5,484, 9,492,
2,608 and 10,100 bytes. All five matched for each file.

```powershell
python -B valkyrie.py run valkyrie-saves -- slot.b --contract blocks.json --profile campaign
```

A separate Windows test used the generated PC slot code, synthetic
world records and shortened writes at the file boundary. The writer
reported errors at all 45 tested write positions. When the first
four-byte write returned three bytes, a previously valid 201,820-byte
slot measured just three bytes after close. A direct overwrite had
already truncated it. Test the previous contents as well as the return
code. Use disposable files only. This experiment does not identify the
cause of any particular player's damaged save.

For a separate switch test, match rows by catalog ID and count each
once. Two 53-row runs on the unmodified player each logged 16 distinct
settings that were saved, marked pending and restored before restart.
The overall result was a failure. Restoring a preference before restart
leaves its effect on the next launch unobserved. Test that launch with
the setting changed, then restore and start again.

Private scripts, local adapters, player files and game data are withheld.
The instrumented checks cannot certify a distribution archive, native
Direct3D 9 or a complete campaign.

### Verify the previous slot and measure startup independently

A follow-up Windows x64 test on the same GTA III PC save format kept
the old slot in place until the replacement had serialized and closed
successfully. Inject short writes into the serializer at each file
write, compare the previous bytes after each reported failure and
repeat with a failing close and a locked destination. Force a test
process to exit after three bytes, then inspect the slot from a second
process. All 45 shortened writes and the separate interruption test
preserved the previous slot. A temporary file survived interruption.
Power loss and a separate progress sidecar were outside this test.

Time an empty generated-data directory with the source folder already
chosen. Measure setup alone separately from a fresh run through the
first game window. Retain the same cache for consecutive opens. Start
a monotonic clock before creating the parent process and record the
child PID, first game window on the isolated desktop and first new menu
capture. Reject stale captures. Record the renderer and capture frame
number. A scripted capture on menu frame 30 includes rendering time.
An empty application cache does not imply a cold operating-system cache.

On Windows x64 with Python 3.11, Direct3D 9 through DXVK 3.1.1 at
1280 by 720, a fresh extraction passed the follow-up switch test.
The two shortcuts each exercised 37 in-session checks and 16 pending
preferences. Capture the initial component set, disable the pending
group and start both profiles again. Each lost the same 92 members
and retained the expected 40. Restore the original selection, start
both again and check set equality. Both recovered all 132. This tests
membership as a group. Individual visual effects still need inspection.

A separate instrumented player repeated all nine processes in the
three-profile cold-load test with the revised overwrite path. All
loaded the new cash values after replacement. The checksum, aligned
record totals and five block contracts passed again with the command
above. The private controller, launcher adapters and input files are
withheld. These checks cover one Windows machine and scripted saves.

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

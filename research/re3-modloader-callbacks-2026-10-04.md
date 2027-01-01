# Mod Loader callback integration for Windows x64 re3

## Question and target

Can a plain GTA III re3 installation load the Cowboy-69 Mod Loader fork while
keeping original game content and zero content mods?

The source target was Windows x64 D3D9/OpenAL re3 at
[`9a7fa478578beaba947ea867c15a25e411d641d8`](https://github.com/novawish/re3/tree/9a7fa478578beaba947ea867c15a25e411d641d8),
with librw revision `8b2caf8f86b4f793d07fbc6b7d0bd4aafd22162f`.
The loader source was
[Cowboy-69/modloader](https://github.com/Cowboy-69/modloader/tree/76c127e983069bcb1308b198c11ce8b81147b0bc),
branch `modloader-re3`, revision
`76c127e983069bcb1308b198c11ce8b81147b0bc`. The original Mod Loader author is
LINK/2012; retain its MIT license and dependency notices.

## Observations and method

The fork exposes an engine callback interface in
[`modloader_re3.h`](https://github.com/Cowboy-69/modloader/blob/76c127e983069bcb1308b198c11ce8b81147b0bc/include/modloader/modloader_re3.h).
The pinned stock engine lacks the corresponding host integration. Copying the
loader alone therefore does not supply the engine callbacks.

An engine adapter was built outside this public library. It supplies the
callback table, initialization and per-frame lifecycle, file redirection and
streaming bridges. Inspection also found that the x64 streaming-information
upper bound needed the engine array's 32-byte stride. A packed declaration's
28-byte size is not sufficient evidence of an array's actual stride.

The loader and ten plugin modules compiled with MSVC 19.29 / Visual Studio 2019;
the engine compiled with MSVC 19.51 / Visual Studio 2026. Both used Windows SDK
10.0.26100. The loader build was Release and the engine RelWithDebInfo.
Local original game assets were independently checked against an installed
depot manifest; they were not published here.

## Validation and reproduction limits

The local method used a clean pinned engine worktree, an independently obtained
loader source archive, component-specific CMake builds, and an isolated game
folder with no content mods. Both builds completed. Patches passed reverse
application checks against the built sources. Starting with the working
directory set to the game root produced the log message
`Mod Loader has started up!` and a splash-texture load.

The loader's `std.asi`, `std.bank` and `std.tracks` modules declined this target
under their upstream support checks. Their presence is not evidence that
retail x86 ASIs or San Andreas bank/track replacements work in x64 re3.

This records successful initialization only. New-game gameplay, model and
texture replacement, script replacement, audio replacement and hot refresh
were not validated. Compilation and callback registration cannot establish
complete ABI or streaming correctness. CLEO AI and the SA-specific SDK routes
in the [reference catalog](../docs/workshop/CATALOG.md#native) were consulted
for applicability, not executed; this was a native re3 engine task.

## Publication boundary

This finding is the public-safe return. Runtime adapter source, build patches,
native binaries, local logs and game payloads stay outside this library under
its [publication boundary](../PUBLICATION.md). This note neither distributes a
loader package nor claims a general supported release. Readers need their own
permitted source/assets and an independently reviewed engine integration.

## Check who calls the plugin

On 31 December 2026 a Windows source review compared two ways to load
an ASI. The useful question is which code makes a visible change after
the library loads.

* [ModernCore by xKumorio](https://github.com/xKumorio/ModernCore/tree/dde5b16c65afe32cf5d38db506eb3717e546a344)
  targets classic San Andreas 1.0 US and SA-MP on x86. Its
  [startup code](https://github.com/xKumorio/ModernCore/blob/dde5b16c65afe32cf5d38db506eb3717e546a344/src/main.cpp)
  installs game-specific hooks. A loader that maps the library into a
  process cannot make those hooks fit a different executable.
* In this [Windows x64 re3 example](https://github.com/darkcenturies/race-n-chase/blob/a41103edfac0550fef355c7460f45a3b854482b1/mods/open_beta/native/BlinkingBlips.cpp),
  the ASI answers a timing question. The
  [radar caller](https://github.com/darkcenturies/race-n-chase/blob/a41103edfac0550fef355c7460f45a3b854482b1/src/engine/upstream.patch#L5240-L5245)
  supplies a clock and skips drawing when the answer is false. A second
  engine can reuse that decision if it supplies an equivalent clock and
  applies the answer at the right point in its own draw routine.

To reproduce the second trace, use the linked public revision and run

```powershell
git grep -n DrawObjective a41103edfac0550fef355c7460f45a3b854482b1 -- mods/open_beta/native/BlinkingBlips.cpp src/engine/upstream.patch
```

For a port, check the executable and plugin machine types first. Record
library load, interface version, live calls and visible output separately.
Compare the same objective with the plugin disabled, enabled and disabled
again, including a pause. A successful function test can still leave the
marker permanently visible if the caller ignores the result.

This review traced public source only. It did not run either plugin, test
them together or establish support for other executables. Local builds,
game files and private integration results are excluded.

### Verify the release architecture

A separate offline check of [ModernCore v1.5 beta by Softik Inquisitor](https://github.com/xKumorio/ModernCore/releases/tag/v1.5)
on 31 December 2026 found one ASI and no replacement executable in
`ModernCore.zip`. Its SHA-256 matched the GitHub release asset digest
`b90e28b4e729a84403b6760a8d50a0df4fd2f172046dcbaae5e1214b1ea4ec30`.
The [build script](https://github.com/xKumorio/ModernCore/blob/dd7ae1114048d3e8c249e029253a64ebb9c0b64f/build.bat)
selects `vcvars32.bat`.

To repeat the check without running the plugin, read the ZIP with Python
`zipfile`, pass the ASI bytes to `pefile.PE(data=payload, fast_load=True)`
and inspect `FILE_HEADER.Machine` and `OPTIONAL_HEADER.Magic`. The observed
values were `0x014c` (x86) and `0x010b` (PE32). Rendering with Direct3D 11
does not convert the host to a 64-bit process. [Windows requires matching
process and DLL architectures](https://learn.microsoft.com/en-us/windows/win32/winprog64/running-32-bit-applications).
This check establishes architecture only. It does not test any mod combination.

### Identify the game port before choosing a plugin

A release inventory on 31 December 2026 compared the Windows x64 downloads
with each project's installation instructions. Read the assets and notes
with `gh release view TAG --repo OWNER/REPO --json assets,body`. Record the
executable source separately from the player's game data.

| Windows download | Required data |
| --- | --- |
| [Hezkore re3 and reVC nightly](https://github.com/Hezkore/hez-gta-re3/releases/tag/nightly-2026-12-31) | Classic PC III or Vice City respectively |
| [Polarrrris reSA test 1](https://github.com/Polarrrris/reSA/releases/tag/v1.0-test1) | PC 1.0 or US PS2 SLUS-20946 version 3.00 |
| [Polarrrris reLCS test 4](https://github.com/Polarrrris/reLCS/releases/tag/v1.0-test4) | US PS2 SLUS-21423 disc image |
| [Polarrrris reVCS test 3](https://github.com/Polarrrris/reVCS/releases/tag/v1.0-test3) | US PS2 SLUS-21590 disc image |

The [Hezkore modding notes](https://github.com/Hezkore/hez-gta-re3/blob/1b638719461118f635023efdf2b403c20d545d84/README.md#modding)
explicitly exclude code-changing DLL and ASI mods. A port accepting the
same game data as a classic PC release says nothing about plugin support.
The inventory checked metadata and instructions only. No compatibility
test was performed on these packages.

### Check the graphics library separately from the renderer

On 31 December 2026 a source comparison followed `RwFrameCreate` into
`rw::Frame::create` in [Hezkore re3](https://github.com/Hezkore/hez-gta-re3/blob/1b638719461118f635023efdf2b403c20d545d84/src/fakerw/fake.cpp),
[reVC](https://github.com/Hezkore/hez-gta-re3/blob/804101c9c1dcb3a0b2e9e0f096475d7732c2771d/src/fakerw/fake.cpp)
and [Polarrrris reSA](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/port/linux/native/frame.cpp).
Check [the build condition for legacy objects](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/port/linux/CMakeLists.txt)
before assuming the presence of RenderWare sources means they run.
The [native Vulkan configuration](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/docs/linux-librw-coverage.md)
uses librw objects. The registry-off configuration retains the legacy objects.

A common frame constructor establishes neither plugin compatibility nor
visual parity. For a visual check fix camera, time, weather and effects,
then compare one feature at a time. Two librw builds cannot establish how
switching from original RenderWare changes a scene. This source trace
did not execute upstream builds or use private captures as public evidence.

### Separate a graphics API change from other performance work

The [ModernCore comparison](https://github.com/xKumorio/ModernCore/blob/dde5b16c65afe32cf5d38db506eb3717e546a344/README.md)
compares stock SA with the whole plugin. To see why that cannot isolate
Direct3D 11's contribution, search for `Dispatch` in the
[depth pyramid](https://github.com/xKumorio/ModernCore/blob/dde5b16c65afe32cf5d38db506eb3717e546a344/src/gfx/retained_hiz.cpp)
and [drawing batches](https://github.com/xKumorio/ModernCore/blob/dde5b16c65afe32cf5d38db506eb3717e546a344/src/gfx/retained_mega_draw.cpp),
then compare the CPU operations in [collision math](https://github.com/xKumorio/ModernCore/blob/dde5b16c65afe32cf5d38db506eb3717e546a344/src/sim/math_sse2_col.cpp).
The graphics work uses the D3D11 context. The vector arithmetic runs on
the CPU. [Khronos demonstrates GPU draw generation and frustum culling in Vulkan](https://docs.vulkan.org/samples/latest/samples/performance/multi_draw_indirect/README.html).
Frustum culling rejects objects outside the view. Depth-based occlusion
also addresses objects hidden within it.

For attribution, hold the scene, visible detail and simulation rate fixed.
Compare the same backend with each optimization off and on. Compare APIs
with equivalent work enabled. Record CPU and GPU frame times, frames
presented and simulation steps separately. This 31 December 2026 source
review measured no speedup.

### Which work can five Vulkan ports share?

The 31 December 2026 source check below uses Polarrrris's Vulkan ports of
III and Vice City. The Hezkore builds above are separate targets. The
reference is [Polarrrris's Vulkan backend for aap's librw](https://github.com/Polarrrris/librw-vulkan/blob/0cc4af5669523418999f9d46f13a497468c9f3fd/VULKAN.md).
Its `src/vulkan` Git tree is `760f8a3998af12fbabe2d480fb0ec9eb91b1c032`.

| Game and inspected timing code | Where the renderer comes from |
| --- | --- |
| [III](https://github.com/Polarrrris/re3-Vulkan/blob/972b5909e3a6c5dac2f2b63cd4c175780a641b0b/src/core/Fixed30.h) and [Vice City](https://github.com/Polarrrris/reVC-Vulkan/blob/c9d7ec6ea7a573582f4c0647b8641d73ad845445/src/core/Fixed30.h) | Both pin that librw commit under `vendor/librw`, including v1.0-test1. Both have an optional fixed-step mode. |
| [Liberty City Stories](https://github.com/Polarrrris/reLCS/blob/a45bc0ac2bd18101534beb99cca37200c48ed445/src/fakersl/Replay.cpp) and [Vice City Stories](https://github.com/Polarrrris/reVCS/blob/775af7ec85976b43a1d8853f7ac0fbfc5cc3a4c5/src/fakersl/Replay.cpp) | Both carry the same Vulkan tree in source. VCS v1.0-test3 matches. LCS v1.0-test4 has a different tree (`4c724157`). Both replay a recorded list between ticks. |
| [San Andreas](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/docs/frame-steps.md) | [Packaging](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/package/build.conf) accepts an external checkout or fetches one. Record it per build. The game interpolates its scene between steps. |

Reproduce the dependency check with `gh api "repos/Polarrrris/REPO/git/trees/REV?recursive=1"`.
Compare the submodule commit or the Vulkan subtree as appropriate. All five
sources support drawing between 30 Hz steps. None of those timing paths
alone establishes the input latency or GPU pose work of ModernCore.

Trace the normal object path from `vkdraw.cpp` to
[`rwvkRecordDraw`](https://github.com/Polarrrris/librw-vulkan/blob/0cc4af5669523418999f9d46f13a497468c9f3fd/src/vulkan/vkhost.cpp#L59-L84).
The SA path goes from `hosted/draw.cpp` through `rwvkWorldDraw` in
`vkworld.cpp` to the same function. The final calls draw one instance.
A common recorder can count submissions. It lacks enough information to
combine them safely on its own.

| Feature | Observation and port boundary |
| --- | --- |
| Geometry reuse and pipeline preparation | Both paths can retain mesh buffers. The shared core prepares pipelines in the background and caches them. Reusing a buffer can still leave one draw per object. |
| Grouping repeated geometry | A candidate for shared code. Each path must supply mesh, material, transform and pass information before recording. Start with identical opaque props. Keep transparent, animated and order-sensitive draws separate. |
| GPU visibility and indirect draws | Searching `src/vulkan` outside external headers for `vkCmdDispatch` and `vkCmdDraw.*Indirect` found neither in the checked implementation. A depth pyramid needs usable depth and conservative bounds. Check disocclusion after a camera cut. |
| HUD and input | The Stories replay keeps the HUD consistent within a tick. This does not demonstrate a cached HUD texture. Games must identify changing icons, text, aim and input. |
| Collision, streaming and shadow lifetimes | Check these in the game. A renderer cannot infer when a game model unloads or a collision result changes from the draw list alone. |

These are source observations and candidate tests. No five-game binary
compatibility, performance gain or visual equivalence was tested. Only
public upstream evidence is included.

### Can one Windows plugin serve those five ports?

A follow-up at the same five revisions searched the game sources for
`.asi`, `InitializeASI`, `Re3GetModApi`, `Re3QueryModule`, `RncModuleV1`
and dynamic library loading. No common ASI startup and gameplay interface
was identified. The scan excluded vendor and third-party trees, journal
entries and files over 2.5 MB. It did not inspect packaged binaries.

Check dependencies separately. The [SA build](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/port/linux/CMakeLists.txt)
embeds [Almamu's gtasamf](https://github.com/Almamu/gtasa-multiplatform-modding/tree/af93ee4125d72ca2d5af43bb07910b85184fb645).
That revision describes startup and shutdown without a working mod runtime.
The name of a framework in a build file is insufficient evidence of plugin
support.

For a shared Windows x64 module, first verify who loads it. Then establish
a versioned set of game callbacks, separate from rendering. A useful test
is to run the same plugin bytes in two different games and count one event
per simulation step at two display rates. Check pause, world reload and
shutdown. Treat a loaded library without those callbacks as a load test only.

### Keep a known working revision for each port

Compare the last accepted game revision and its renderer separately.
On 31 December 2026 the [III comparison](https://github.com/Polarrrris/re3-Vulkan/compare/v1.0-test1...972b5909e3a6c5dac2f2b63cd4c175780a641b0b)
had one changed file, `src/extras/debugmenu.cpp`. The [LCS comparison](https://github.com/Polarrrris/reLCS/compare/v1.0-test4...a45bc0ac2bd18101534beb99cca37200c48ed445)
had 55 changed files, including 23 under `vendor/librw/`. These are file
counts from `gh api repos/Polarrrris/REPO/compare/TAG...REV`. They do not
measure merge conflicts. Check large comparisons locally for omitted files.

Keep shared extensions outside the downloaded source. Test a new revision
in a clean build directory with the same extension revision and a small
game-specific adapter. Record the resolved renderer commit or subtree
even if the build accepts a directory supplied by the caller. A changed
submodule pointer requires comparing the referenced library too.
Validate the initialisation, gameplay event rate, save round trip and
shutdown before promoting the new combination. Retest all consumers of
a changed shared component. This comparison checked source metadata only.

### Distinguish world updates from rendered frames

On 31 December 2026 a Windows x64 check of [reSA's frame loop](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/docs/frame-steps.md)
with [librw-vulkan](https://github.com/Polarrrris/librw-vulkan/tree/0cc4af5669523418999f9d46f13a497468c9f3fd)
confirmed two different rates in the same gameplay interval. With
`GTASA_PORT_RATE=1`, the trace labelled `rate:` follows the game step
counter at about 30 per second. The renderer can submit many pictures
between steps. An extension running once per picture would apply a
gameplay change too often.

To reproduce with your PC data on an isolated desktop, use a separate
profile with `FrameRate=0` and `VerticalSync=0`. Set `GTASA_PORT_TRACE=1`
and check the logged play limit and actual swap mode. Use the SDL test
pad's `screenshot` command twice in one stationary view after loading.
Divide the difference in renderer frame numbers by elapsed wall time.
Keep the same resolution and `DrawDistanceToFog` value when comparing
builds. Screenshot readbacks add overhead and submitted frames do not
measure display scanout. Render queue waits include time spent waiting
for the worker and cannot establish GPU saturation on their own.
This was a counter check with a local test build. No multiplayer or
cross-game benchmark was performed. Game files and captures stay private.

### Measuring GPU batching and visibility separately

A 31 December follow-up used the same Windows x64 revisions above, SDL2,
an RTX 5070 and native Vulkan 1.4.357. The reference for the experiment was
[Softik Inquisitor's ModernCore retained renderer](https://github.com/xKumorio/ModernCore/tree/dde5b16c65afe32cf5d38db506eb3717e546a344/src/gfx).
Its D3D11 code and measurements apply to a different player. Check the
depth convention in a new backend before translating the visibility test.
For conventional depth cleared to 1 with a less-or-equal test, use the
farthest depth in each covered tile. A gap must keep a candidate visible.
Treat near-plane crossings conservatively. Depth from a different camera,
an old frame or before a clear can hide visible objects.

In a local test build at 2560 by 1440, with `DrawDistanceToFog=1`,
the first outdoor scene showed fewer graphics calls after grouping
compatible meshes. The visibility pass rejected additional meshes but
sometimes lowered throughput. Building and sampling the depth hierarchy
also costs time. Fewer submissions alone did not predict the faster mode.

For comparison run a baseline, a grouped path and the same grouped path
with visibility testing. Check the logged mode, resolution and actual
projection. Keep simulation timing and object ranges fixed. Compare
stationary views and a moving camera near building edges. Log candidates,
indirect calls, rejected meshes and presented pictures separately. Inspect
the captures before using a run. Traffic and streaming still vary between
starts. The local adapter, game inputs, timing logs and pictures are
withheld. No general speed claim follows from this short scene.

### Distinguish scene reuse from command buffer reuse

The same revisions and test system also exercised two different forms of
replay on 31 December. See the [ModernCore command list implementation](https://github.com/xKumorio/ModernCore/blob/dde5b16c65afe32cf5d38db506eb3717e546a344/src/gfx/d3d11_replay_cl.cpp)
and the Vulkan rules for [rendering flags](https://docs.vulkan.org/refpages/latest/refpages/source/VkRenderingInfo.html)
and [secondary commands](https://docs.vulkan.org/refpages/latest/refpages/source/vkCmdExecuteCommands.html).

1. Count rigid draws that skip game-side material setup separately from
   draws in previously recorded GPU command buffers. A high count for
   either can coexist with little or no gain in submitted frames.
2. Keep the current view, fog plane, lighting, transforms and bone palettes
   live. A camera move can change which submeshes a visibility check rejects.
   Validate material and geometry lifetimes through the last queued use.
3. For indirect draws, compare the effective pipeline, dynamic state,
   attachment formats, argument ranges and resource bindings. Refill the
   current frame's arguments and poses even on a hit. Fence the slot before
   reusing its buffers. Check feature support before mixing inline and
   secondary commands in one rendering pass.
4. Time the scene on the GPU and report the scope of both timestamps.
   Compare against the total frame budget. CPU time spent presenting or
   waiting on a slot can overlap GPU work. Adding those intervals to the
   GPU time double counts work. Check motion, transparency and the HUD in
   the captures, and compare the same executable with reuse disabled.

The check covered a short outdoor walk and traffic on a single GPU.
No evidence of parity across renderers, long sessions or multiplayer is
implied. Private code, game data and captures stay outside this library.

### Check which clock reads the mouse

A smooth camera pan alone cannot tell you when the game sampled input.
For GTA III, inspect the normal gameplay path in
[Hezkore's main loop](https://github.com/Hezkore/hez-gta-re3/blob/53a62b5be77ad0490d035bbf0cda9723ec0a4636/src/core/main.cpp#L1743-L1811).
The mouse update runs before the loop over logical steps. The active
gameplay camera can run after that loop even when no step ran.
For San Andreas, compare
[Polarrrris's step gate](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/src/Game/Core/Main.cpp#L998-L1012),
[gameplay input and camera](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/src/Game/Core/Game.cpp#L553-L667)
and [picture interpolation](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/src/Game/Core/FrameSteps.cpp#L941-L966).
The gameplay path reads the pad on a game step. Extra pictures blend
stored views and restore the game state. Menu input has its own path.
These observations concern game code, independent of OS event polling.

To repeat the source check, search each pinned tree for the calls with
\`git grep -n -E 'UpdateMouse\(|CPad::UpdatePads\(|TheCamera.Process\(|CFrameSteps::BeginFrame\(' -- src\`.
Trace the active build switches and separate paused menus from play.
For a runtime comparison, log event arrival, game step, camera change
and display submission on one clock. Replay the same timed turn at
several display rates. Check the first changed view, final heading,
shots per press and the first frame after unpausing. This is a source
comparison only. Input latency and gameplay parity remain unmeasured.

### Match the view before comparing high frame rates

A Windows x64 check on 1 January 2027 used the PC map of GTA III in
[Hezkore's re3 nightly](https://github.com/Hezkore/hez-gta-re3/releases/tag/nightly-2027-01-01)
with DXVK 3.1.1 and [Polarrrris's native Vulkan test](https://github.com/Polarrrris/re3-Vulkan/releases/tag/v1.0-test1).
The same fixed street views were also tested in a separate
[reSA](https://github.com/Polarrrris/reSA/tree/8fcf1fc51feed9c9c0913f52df0581d160cf8e42)
experiment with converted assets. Camera coordinates alone failed to
match the rendered scenes. In the conversion the underside of an elevated
railway was missing in one of the comparisons. A second check caught a
window requesting 1440 pixels of height but receiving 1421. Both issues
would be invisible in an FPS table.

For a reproducible check with locally owned game data:

1. Fix the simulation time, weather and traffic. Use one stationary
   view, then reverse direction. Hold each long enough for streaming.
   Check the HUD clock and a landmark before accepting a timed interval.
2. Record the swapchain extent and active presentation mode after the
   last resize. Check each game's far plane, distant buildings, water,
   post-processing and HUD separately from its draw-distance slider.
3. On an unswitched test desktop count successful Vulkan presents over
   elapsed time. Exclude loading, menus, camera changes, screenshot
   readbacks and their settling time. Report submission rate separately
   from physical display refresh. Compare renderers through the same
   counter and label any translation layer. A translated test cannot
   establish native D3D9 performance.
4. Repeat with command counts separately from the light timing pass.
   Distinguish newly recorded draws from replayed command buffers.
   Hold the game and camera constant when toggling individual optimizations.
   A difference between two engines alone cannot isolate one optimization.

Native D3D9 initialization failed on this isolated desktop. The test
used an RTX 5070 and a 1920 by 1080 swapchain. The observations concern
short fixed views only. Game assets, local builds, test scripts and
private measurements remain with their owners.

For a closer comparison of builds based on the same source, use the
exact upstream revision and its matching librw dependency. A follow-up
with [Hezkore 5f84f8d3](https://github.com/Hezkore/hez-gta-re3/commit/5f84f8d3f1ee1c7a81f82dd0b325726a69c96aaf)
used the same MSVC x64 Release toolchain and DXVK 3.1.1. Run A then B,
then B then A. Discard a pair if another game overlaps either launch.
Skip the first complete cycle of both views on each launch. Start each
view clock when the camera reaches the target position and direction.
Capture a frame before timing, then count successful D3D9 Present calls
from 2.0 seconds inclusive to 5.0 seconds exclusive. Keep all timed
passes and report both directions separately. This measures application
submission rate through DXVK. A monitor refresh counter measures something
different.

### Identify the data format before choosing a Stories player

[reLCS Legacy](https://github.com/Polarrrris/reLCS-Legacy/tree/92a0ee371364bb42cecd0648c71a489a38de2092)
reads converted files. [reLCS](https://github.com/Polarrrris/reLCS/tree/v1.0-test4)
uses PS2 game data. A Windows check on 1 January 2027 found a converted
installation containing three map manifests, including GTA3.DAT and
GTA_VC.DAT. A filename check alone can therefore select the wrong game.
Check the directives in gta_lcs.dat, the referenced map files and the
matching model directory together. For extracted discs, check SYSTEM.CNF,
the boot file and the script location together. Keep saves for the two
layouts separate. A missing disc boot file does not establish that the
converted game is missing.

In a local host, verify a game-specific ID and interface version before
dispatch. A plugin that reports frames at controller setup demonstrates
menu callbacks only. Check a capture from the first controllable scene
before reporting gameplay. Keep the module path independent of the selected
data directory and test reading the original data without running its
bundled executable.

For [reVCS v1.0](https://github.com/Polarrrris/reVCS/tree/v1.0), the tested
US PS2 layout has SYSTEM.CNF pointing to SLUS_215.90 and MAIN.SCM at the
disc root. A Windows x64 check reached the first bike objective twice on
native Vulkan. When a launcher starts a separate player, follow the child
process, verify its executable path and check that its window stays on the
isolated desktop. Capture a gameplay frame from that player and check both
processes at exit. A picture from the child cannot establish that it receives
the launcher's in-process plugin callbacks.

To check a frame observer across a process boundary, count successful and
suboptimal Vulkan present calls in the player. A counting semaphore preserves
bursts that a single boolean or event can collapse. Drain pending counts at
shutdown and compare them with callbacks received by the host. A Windows
test matched the totals both with a capture layer and without one. Check the
first objective separately, since menu frames also contribute. Arrival times
can include queue delays. Measure display refresh and GPU time separately.
Access to game objects requires its own test.

The upstream [reVCS program](https://github.com/Polarrrris/reVCS/blob/v1.0/src/skel/Program.cpp)
and [reLCS program](https://github.com/Polarrrris/reLCS/blob/v1.0-test4/src/skel/Program.cpp)
include a diagnostic `StateLine`. A parent can read the game clock and
player coordinates from this stream. Treat the latest complete line as a
sample. Output buffering can delay it, and multiple presents can share one
sample. Do not infer a physics tick, vehicle velocity or an active mission
from the line count or script identifier. Check the clock advances and a
player appears in actual gameplay. Test fragmented lines and shutdown
separately with a synthetic child.

### Distinguish shared data access from shared simulation

Test a single executable with its optional modules absent. Track child
processes and loaded modules from chapter selection through the first
objective. Matching screenshot dimensions or shared Vulkan commands do
not identify which code executed the objective.

For SCM files, bound each forward jump by the input length, validate the
mission directory and read the first and last missions independently. On
Stories layouts with two leading size words, offsets are relative to the
script after that prefix. An extended mission directory can have an extra
word before the offsets. Successful reads establish directory compatibility
only. Verify instruction decoding and save round trips separately.

For IMG files keep original slot order and empty slots if the engine uses
directory indices. Expose a separate name lookup for readable entries.
Check both sidecar DIR files and embedded VER2 directories. For packed
disc layouts, identify the asset class before reporting coverage. Reading
the motion capture archive alone proves nothing about world streaming.

## Diagnose enhanced textures with an interface mod disabled

A 26 December 2026 read-only check on Windows x64 with classic GTA III PC
data found an important distinction. Disabling an overlay leaves the
next available file in effect. That file can itself be a replacement.

1. Resolve the shortcut and inspect the saved selection, the generated
   mod list and the active loader include list for that profile. Check
   the profile directory and any shared cache for both texture dictionaries.
2. Follow the [file selection order](../docs/workshop/PRODUCTION.md#verify-selection-and-rollback)
   of the specific build through to the configured data directory. Compare
   each candidate with a known original from the same PC edition using
   PowerShell Get-FileHash. Check both dictionaries independently.
3. Compare dimensions by texture name inside each dictionary. In this
   case both HUD files had 38 named entries. The replacement radar icons
   measured 64 by 64 pixels where the reference used 16 by 16. The main
   font sheet measured 2048 by 2048 instead of 512 by 512. The alternate
   font sheet kept its original dimensions, so checking that sheet alone
   would have missed the difference.

The profile had no enabled interface replacement and neither dictionary
was present in its higher-priority lookup locations. Both files at the
configured source differed from the independently verified originals.
This check used saved state, source inspection and Python 3.11 read-only
texture metadata. It did not trace a running renderer or establish who
installed the files. Game data and private configuration remain local.

### Validate two texture switches independently

A follow-up on 26 December 2026 used a Windows x64 GTA III PC source
build with MSVC 14.51. A local mod installation receipt identified
both replaced files. The two installed SHA-256 values matched the
corresponding entries in the installer payload. Two preserved pre-install
files matched independent PC originals. Timestamps alone would not have
identified the source. When checking installer recovery data, validate
the contents of each file before using it. A numbered recovery slot
can hold different data on another machine.

To reproduce the selection check, use a fresh profile and two locally
licensed texture dictionaries with distinctive dimensions. Resolve each
dictionary independently before starting the renderer. After the first
gameplay frame, inspect the raster width of the bound main font and
sniper weapon icon. Compare both values on every restart.

| Selection | Main font width | Weapon icon width |
| --- | ---: | ---: |
| Fresh profile | 512 | 64 |
| Enhanced font only | 2048 | 64 |
| Enhanced HUD only | 512 | 256 |
| Both enhanced | 2048 | 256 |
| Both disabled again | 512 | 64 |

These measurements came from five starts using the
[isolated desktop method](re3-d3d9-offscreen-capture-2026-12-24.md)
with the D3D9 player through DXVK. The final row checks for stale
overrides in a warm cache. Width distinguishes these particular inputs.
It cannot distinguish two textures with different pixels at the same
size. Use verified file identities alongside the raster measurements.
The test exercised startup selection, not live replacement or every
language-specific dictionary. The integration, captures, game data
and installer records remain private.

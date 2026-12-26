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

## Profile roots and script discovery, 26 December 2026

On Windows x64, a re3 gameplay process can run with a profile cache as
its working directory. In that arrangement [Seemann's CLEO Redux
1.6.0](https://github.com/cleolibrary/CLEO-Redux/releases/tag/1.6.0)
identified re3 correctly but searched the cache for scripts. Check the
absolute scan path in the runtime log. Seeing the ASI loaded alone does
not establish that a script ran.

For a local reproduction, follow the [upstream installation
guide](https://re.cleo.li/docs/en/installation.html) with the portable
x64 package and the matching build's PDB. Use a single disposable
JavaScript file that logs a unique marker. Compare initialization with
the profile directory current and with the executable directory current.
Restore the gameplay working directory before starting resource readers.
Do this during startup before concurrent relative file access. Check a
fresh log for host recognition, the intended script path and the marker.
The log can be replaced at each launch.

The second arrangement found the same script across profiles in isolated
D3D9 gameplay through DXVK. The runtime explicitly reported no compiled
CLEO script support on this re3 host. It also logged unknown version
1.1 messages during command registration. This probe establishes basic
JavaScript execution only. TypeScript, individual game commands and
other targets were outside the check. CLEO AI was not run. No script
analysis was needed for the single logging call.

The version shown on the host line is separate from the version tags
in the [command definitions](https://re.cleo.li/docs/en/definitions.html).
In [GTA III definitions 0.396](https://github.com/sannybuilder/library/blob/871aaf55ce3fe2cdaa8ed25029270bdefe5186e4/gta3/gta3.json),
seven audio and six ImGui commands listed both 1.0 and 1.1. A controlled
repeat with the same executable and script omitted only the 1.1 tag on
these commands in the local re3 copy. The host version stayed unchanged,
the marker still appeared and the 39 unknown version messages fell to
zero. This does not verify the operation of those commands or justify
changing the reported executable version. Recheck on library updates.

For live mod checks, capture the initial selection, process ID and
effective providers. Change each row in both directions inside that
process. Compare the restored provider set and check for duplicate
ownership, including when generated stream files survive a warm start.
Use separate consumer checks for loaded meshes, placements, collisions
and textures. A changed menu value cannot establish a changed scene.
The integration, game assets, private symbols and logs stay local.

For a rendering comparison, keep the same executable, profile, camera,
renderer, resolution and frame cap. Warm up each pass, then alternate
the provider on, off and on again. Log frame intervals using a monotonic
clock and count frames above the target budget (16.67 ms at 60 Hz).
Report the sample length and percentiles alongside the average. Compare
matched images to catch changes in lighting, visibility or draw order.
A short fixed-camera pass cannot establish a frame rate floor during
streaming, heavy traffic or changes in weather.

For a chase or collision, timestamp actual contact, the damage impulse
and the pursuit state. Keep image readbacks in a separate run. Sample
private bytes, working set and local and nonlocal GPU allocations on the
same clock as the frame intervals. Record the adapter, sampling cadence
and competing load. A resource pool can grow a few frames after an
impact and then stay level. Check the timeline before attributing a
slow frame to that growth. Repeat with the effect disabled and extend
the observation window after the vehicle stops.

### Keyboard hints on a custom menu canvas

A menu that draws its own captions can bypass the input substitution
used by gameplay messages. Reuse the loaded keyboard sprites through
the host. Keep action selection and spacing in the menu module. Check
that the host advertises the drawing callback before reading any field
appended to an older interface. Validate every requested texture and
raster before drawing a multi-key hint. If one is missing, print a
single readable text hint for that action. Restore the texture binding,
filter and vertex alpha after drawing.

A synthetic canvas check covered four widths, an older interface, an
absent callback and missing individual keys. The gameplay and map
captures served a separate purpose, checking the actual art, labels
and spacing. These checks cover keyboard hints only. Verify controller
glyphs and live binding changes separately where supported.

### Measuring startup with a mounted mod library

Time the complete launch from immediately before process creation through
the first game window. If a launcher starts a child, match the window owner
to the process that renders the gameplay capture. Record the first menu and
controllable frame separately. Rotate profiles on the same cache and retain
the initial setup pass and each repeat. A single-profile loop can miss
invalidation caused by switching mounts.

In a Windows test, adding and removing hard links changed NTFS change times
while the file ID, length and written time stayed the same. This triggered
unnecessary archive reads on the next launch. A safe test held the verified
file open for reading with delete sharing and no write sharing during the
mount. Before updating the change time in the verification record, it
checked that the path still resolved to the same locked file. Test a
replacement and an edit with the old written time restored as negative
controls. Keep the executable and plugin integrity checks independent.

### Timing input readiness on a Windows frontend

Record QueryPerformanceCounter immediately before CreateProcess and after
the first frame that presents a successful navigation change. Send a single
Down edge through the normal controller dispatch on the initial menu and
restore the saved controller state. Retry only when the menu still ignores
input. Check that the selected row changed on the same page and remained
selected through presentation. Reject stale records, mismatched process
IDs, different counter frequencies, and samples outside the process lifetime.
Window creation, logo display and the first passive menu paint are separate
events. The measurement ends at the presentation call, before monitor scanout.

Compare the same resolution, renderer, movie policy, audio configuration
and process entry point. Keep the setup pass separate and record every
subsequent sample, including slow ones. Repeat after changing a single
resource and after switching profiles. Record missing reference assets.
See Microsoft?s [performance counter guidance](https://learn.microsoft.com/windows/win32/sysinfo/acquiring-high-resolution-time-stamps).

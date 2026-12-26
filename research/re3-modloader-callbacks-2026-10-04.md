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

### Does the HUD draw the selected digits?

In December 2026 four matched GTA III PC gameplay runs used one Windows
build at 2560 × 1440 with D3D9 through DXVK 3.1.1.
Only the digit switch and HUD colour varied. The module reported the
requested switch state in every run.

| Change | Held fixed | Changed pixels |
| --- | --- | ---: |
| Digits off to on | Stock HUD | 0 |
| Digits off to on | Coloured HUD | 0 |
| Stock to coloured HUD | Digits off | 85,975 |
| Stock to coloured HUD | Digits on | 85,975 |

For each run crop 736 × 336 pixels at (1772, 42) from the top left of
the unscaled frame. Keep the displayed values and background identical.
Compare RGB24 bytes and count each pixel once if any channel differs.
The SHA-256 hashes of the two crops matched within each HUD style.
The colour control confirms that this comparison detected a visible
change in the region. It cannot identify which font drew a digit.

Source inspection identified an older font bank that the native HUD
skipped. Trace a displayed number to its draw call and inspect the font,
texture and glyph coordinates there. Limit changes to that draw and
restore shared font state afterwards. Repeat the four checks and compare
the same menu page separately to catch unintended changes.

Four matched runs after the correction showed that switching the digit
font changed 23,298 pixels on the stock HUD and 24,210 on the coloured
HUD. Both comparisons had zero changed pixels outside the cash rectangle
within the crop. Measure `35 ≤ x < 501` and `96 ≤ y < 168` from the top
left of the 736 × 336 crop. One earlier capture ended 0.2 game units
short and was repeated to match the other endpoints. This check covers
only the HUD crop. Menu appearance needs a separate comparison.

The [rendering comparison tool](../docs/VALKYRIE-DEVELOPMENT-TOOLS.md#valkyrie-rendering)
can compare opaque crops at zero threshold. Its synthetic comparison
and camera check passed separately using Python 3.11 and Pillow 13.

```powershell
python -B -m unittest tooling.source.workshop.tools.gta3.tests.test_tools.PublicTools.test_rendering_measurement_and_camera_guard
```

The private build, captures and source are withheld, so these exact
counts cannot be reproduced from the library.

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

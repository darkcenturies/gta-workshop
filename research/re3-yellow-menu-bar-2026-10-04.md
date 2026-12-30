# GTA III re3 main/pause menu yellow strip

## Question and target

Can the wide yellow strip behind the bottom pause-menu page title be removed
without replacing the engine executable or changing menu navigation?

Inspected re3 source revision
`9a7fa478578beaba947ea867c15a25e411d641d8`, Windows x64 D3D9, with
independently supplied GTA III menu assets. The local executable SHA-256 was
`041d907d13395cca54ffb550bdd34f1ca585e470c1c87a3450de30ac8726732d`.
This exact target observation does not establish original GTA III binary-hook
compatibility, other re3 builds, PS2-style menus or other language files.

## Observations

The main/pause background is the texture named `mainmenu24` in `menu.txd`.
The yellow strip is baked into its pixels. Merely suppressing a rectangle
draw does not remove the strip. There is also an explicit yellow rectangle
in the frontend's red delete-background branch, which is a different case.

Page titles are drawn separately through `CFont::PrintString`. The pause and
start screens reference GXT keys `FET_PAU` and `FEM_MM`. The engine's American
English language loads `AMERICAN.GXT`; an accompanying legacy `ENGLISH.GXT`
can have a different key set and is not selected by this frontend.

The inspected native texture had platform ID 8, raster format `0x600`,
512 by 512 pixels, 32-bit raw BGRA, one level, raster type 4 and no compression.
GXT key entries were 12 bytes: a 32-bit TDAT offset and an eight-byte key.
Blanking each target's first UTF-16 code unit retains dictionary lengths,
key offsets and the menu's header-layout branch.

## Method and actual validation

The graphics/native routes and Dryxio reference catalog were consulted.
The exact-target re3 frontend and text loader provided applicable evidence.
CLEO AI, San Andreas SDKs, Ghidra and native hook tools were not executed;
the selected route was an asset edit with no runtime hook or engine rebuild.
The texture method family was consulted, but its legacy tools were not run.

A private builder parsed bounded RenderWare chunks, identified exactly one
mainmenu24 texture, checked its original payload hash and encoding, replaced
its RGB pixel payload, and preserved all alpha bytes and every other byte of
the dictionary. It also validated unshared GXT text offsets before blanking
the two titles. No game inputs or mod implementation are included here.

Two built-in image generation edits were evaluated. Cropping a generated
43-pixel restoration into the original texture left visible palette and
contour seams. The final version used the complete retouched background;
it has small artwork differences and is an approximation, not recovery of
the obscured original source art. The other textures, including nine map
tiles, stayed byte-identical. This negative result matters when pixel-exact
preservation is required: generated inpainting must be checked after actual
asset composition, not just as a standalone image.

Python 3.11 and Pillow package generation passed. The 10,244,648-byte TXD
changed at 747,275 byte positions, all inside the selected texture's RGB
payload. The 220,708-byte American GXT changed at only two byte positions.
Python compilation and PowerShell syntax parsing passed. Installation and
restoration against copied local fixtures recovered both original file
hashes exactly. A repeated restore and a different artwork input were
refused before writing. The exported texture was visually inspected.

The initial package used direct root-file replacement. A subsequent owner
instruction required all content mods to load through Mod Loader. The asset
package was revised to use an ordinary mod folder, restoring the original root
TXD/GXT from verified backups. The texture and text handlers recognized and
installed both replacements, and an isolated startup remained running.
Mod-folder removal and reinstall also passed. See the
[distant-corona finding](re3-distant-coronas-2026-10-04.md) for the shared loader
target and profile experiment. Menu navigation, final in-game appearance and
other language variants remain untested; startup does not prove gameplay.

## Shared backgrounds in the Extended host

A later owner screenshot showed Language setup with its black page title over
bare artwork. The Extended frontend reuses mainmenu24 for multiple pages, so
preserving every other named texture does not preserve every submenu background.
Screen selection and fade selection must also be inspected before claiming that
an edit affects only main/pause appearance.

The separately authorized standalone integration prepares an unretouched stock
mainmenu24 copy locally in the frontend dictionary. With both main/pause title
strings blank, its compatible host selects that copy for submenus sharing the
background, including previous/current fade layers. Main/pause keep the cleaned
texture. This route adds native host support to the earlier asset-only method;
the root and cleaned menu dictionaries remain unchanged.

The [version 0.1.2 source correction](https://github.com/darkcenturies/re3-extended/commit/53a2c3cb40bd246e138d097d3d21683083194bca)
passed seven asset tests and an isolated engine check: the copied texture loaded,
Language selected it, and Main retained its cleaned background in four feature
toggle states. All original pixel/native-payload bytes outside the renamed texture
field were preserved. World startup, frontend cleanup, profile ignore/re-enable
and text reload also passed a loader lifecycle check. The installed source save,
current preferences and both menu dictionaries were preserved. Actual submenu
appearance and other-language behavior remain owner checks. See the
[extended compatibility finding](re3-distant-coronas-2026-10-04.md) for the
camera/input audit and standalone build evidence.

## Offline native fallback and a reversible INI gate

The subsequent standalone 0.1.3 design assumes installed default GTA III assets
and removes the user-facing asset-generation step. Its host reads the original
root menu dictionary at runtime. It selects a locally installed retouched texture
when available; otherwise it reconstructs only the detected footer band by
blending adjacent image rows. This is an approximation, with no claim to recover
the obscured source artwork. No texture dictionary or GXT from the game is in
the public download. Missing labels use authored native strings; existing custom
and blank strings keep precedence.

An independent CleanMenu gate selects both background and title. Disabling the
gate or master restores the original main/pause background and visible title;
shared submenus select the stock background in every state. An optional local
import preserves a retouched texture's payload under a separate name, allowing
the older asset mod to be ignored without distributing its artwork.

Ten synthetic asset checks passed, including imported texture byte preservation,
native/authored text parity and an exact ten-file icon/sound scope built without
game inputs. An owned Windows fixture with its generated frontend/GXT removed
passed CleanMenu on/off/on/master-off snapshots: the native texture was available,
main/pause background and title followed the gate, and Language retained the
original background. A separate camera/menu probe retained the mouse-orbit
option, its saved preference and eight audited native display entries in all
four Controls/master states. This proves engine selection and key coverage,
not final screenshot quality, other-language layout or complete gameplay.

This integration is now included in
[release 0.1.3](https://github.com/darkcenturies/re3-extended/releases/tag/v0.1.3),
from merged main revision 3e537411. The
[offline packaging finding](re3-distant-coronas-2026-10-04.md#released-013-evidence)
records the platform build, archive and publication checks. Local integration
preserved the existing retouched payload and original source files, appended the
INI gate, and ignored the legacy folder through the active loader profile. The
release contains authored prompts/sounds and native fallback code; its ZIP has
neither the retouched artwork nor a game text dictionary.

## Packaged retouch parity correction on 2026-10-05

The owner corrected a distribution mismatch: the installed polished retouch and
the public adjacent-row reconstruction did not have identical pixels. The
separately authorized standalone port now commits the exact retouched background
and builds one named texture into extendedmenu.txd for all three platforms.
It does not copy the complete game menu/frontend dictionaries or GXT. Original
Rockstar artwork attribution is retained; the code license does not relicense it.

The source PNG SHA-256 is
`fde1c2b29f059f9adfcd0751d44cf9846453eac86d3097a49c8460d5b92a8465`.
The generated single-texture dictionary SHA-256 is
`ff379957b520be1fa5d78425f63d9f14fb96e92c2816dc714dfbc11b6498780c`.
All 1,048,576 RGBA bytes matched the earlier installed retouch. The source
requires no game installation to build this payload. The compatible host asks
the platform's Mod Loader callback for the texture path, preserving loader
selection; an imported custom frontend texture retains precedence.

An owned Windows fixture temporarily withheld all older Clean Menu files and
the locally merged frontend dictionary. Loaded texture readback matched the
source in all four CleanMenu/master states. Main/pause background and titles
followed the gate, while Language retained its stock footer. Mouse orbit, its
saved value and eight native display entries also survived Controls/master
transitions. Ten asset tests, native settings/plugin/folder/blur tests and
installer/package checks passed. Native Linux and Apple Silicon CI compilation
passed; actual gameplay on those platforms remains untested. The earlier
releases above retain their original payloads and limitations.

The reviewed change is merged in
[standalone PR 6](https://github.com/darkcenturies/re3-extended/pull/6), main
revision `4c099d79fa00d4aa1326b0930fdbc98ff0d47d23`.
[Main run 37235526360](https://github.com/darkcenturies/re3-extended/actions/runs/37235526360)
passed all three platform builds and the release job, publishing
[version 0.1.5](https://github.com/darkcenturies/re3-extended/releases/tag/v0.1.5).
Independent release downloads matched Actions artifacts 11315458189 (Windows),
11314798517 (Linux) and 11314969081 (Apple Silicon), including every manifest file
hash and the exact retouched pixels. PE/ELF/ARM64 architectures, native Mac
library paths and executable permissions passed. The 375-setting registry
fingerprint is unchanged; the shipping Windows host has no test export.

| Platform | Files excluding manifest | Release ZIP SHA-256 |
| --- | --- | --- |
| Windows x64 | 32 | `ee434d7fb3ed58ca5480f18b618fc793a9a2fa826e892de1be813600d71c1a57` |
| Linux x64 | 43 | `06bbc3a3efd2083b89e26ab82d65f4697d56e6c48ba4ace10c6e086c42d9a489` |
| macOS ARM64 | 25 | `e38cefd00a2db0aef3aab05a97a41278d6bdc5a97e8a376346ff9fa07d6436bc` |

This library receives the method and evidence only;
the retouched asset and implementation stay in their separately approved
standalone destination.

## Distinguishing a page from the menu frame

A pause root and a character browser can share a background without sharing
an input handler. Check the same page in each build before inferring which
part changed. For the Windows x64 GTA III source workflow, compare three
separate views.

1. Pause at [0:13 in Sergiu's skins demonstration](https://www.youtube.com/watch?v=AZaHHR5vpCM&t=13s).
   The pointer is over one row while the current label names another. The
   model, column headings, current label and page number sit above two rows
   of categories. Record hover, current selection and active category
   separately. This frame does not establish the startup screen.
2. At [0:31 in the same clip](https://www.youtube.com/watch?v=AZaHHR5vpCM&t=31s),
   the cash line spans the clock and weapon columns. Compare with the
   [night drive at 1:56](https://www.youtube.com/watch?v=1nbPO3HZH_E&t=116s).
   Use the game viewport as the coordinate system. Exclude player controls
   and letterboxing. Compare the radar and weapon art independently of the
   status text, since they can remain unchanged when the counters change.
3. In an independent build, check the root page, the character page with
   pointer and selection separated, and play after closing the menu. Record
   the active profile and whether the replacement was actually loaded.
   Compare a fresh profile with an existing explicit choice before blaming
   missing files on packaging.

Check the numerals separately from their positions. In a GTA III re3
Windows x64 Release capture at 1280 by 720 (D3D9 through DXVK 3.1.1),
the cash line spanned both columns but the currency mark looked like a
five and adjacent zeros crowded together. Source inspection showed that
the counters used geometric strokes independent of the text atlas. Trace
the clock, cash and ammunition draw calls before changing font settings.
Compare the dollar sign, the gap between zeros and the openings inside
each digit at native size. These checks identify a legibility problem
without establishing which typeface the reference footage uses.

For a follow-up check, hold the clock at 12:30 and cash at 1516 in an
isolated test. Compare the gameplay frame with the clip above at 0:31.
[reLCS](https://github.com/revcs/relcs/blob/90f42b7fddacae3f91f14b187b957bf976b00db1/src/renderer/Hud.cpp#L1580)
and [reVCS](https://github.com/Polarrrris/reVCS/blob/877b0b34d4341cbb6a1a9fcf8ece70003bd33400/src/renderer/Hud.cpp#L867)
both draw clock and cash from a numeral sprite sheet and give the colon
less room. A separate Windows x64 Release test on DXVK 3.1.1 at 1280 by
720 used the loaded heading face with fixed advances. The zeros separated
and the colon sat between the digit tops and bottoms. The local glyphs
retained texture wear, and the weapon tile remained different. The test
establishes a spacing method, not the identity of the original artwork.

For a split installation, a populated skin list and a visible background
are insufficient proof of a working preview. Check that the animation reader
and bitmap loader can both resolve the installed game data when the working
directory contains empty folders with the same names. In a Windows x64
1280 x 720 isolated DXVK check, the list populated without a model until
these reads used the game-data search path. A repeat capture showed the
full figure. A separate native D3D9 attempt could not open a display
adapter on the isolated desktop. That result says nothing about the
renderer on the interactive desktop.

Capture Pause after gameplay begins, too. Selecting the page number on a
cold start can exercise a different set of actions. Check map texture
availability separately from the minimap, confirm that the initial view
contains the player and inspect the text for unresolved localization keys.
Record the first playable frame at a fixed clock time for the HUD comparison.
A successful return from Pause tests resumption, not a complete playthrough.

The [LCS frontend](https://github.com/revcs/relcs/blob/lcs/src/core/Frontend.cpp)
and [Miami frontend](https://github.com/revcs/relcs/blob/miami/src/core/Frontend.cpp)
both enumerate skins and format dates in the player setup routine. Visible
date columns alone cannot identify a donor. The comparison above used
public frames and a source review. It does not establish asset identity,
a code port or new gameplay verification. Private captures, code and
profiles are withheld.

### Test the first visible page before forcing a destination

A selected tab and a loaded page can disagree. In a GTA III Windows x64
source build, a fresh launch highlighted a category while leaving the body
empty. A test that assigned the target page before capture missed this.
The same problem can occur on pause. Capture the normal start, request a
real pause from gameplay and assert the resulting page before any forced
navigation. Compare the artwork at an unobstructed point before and after
a page change to detect stacked full-screen tint passes.

The repeat used D3D9 through DXVK 3.1.1 at 1280 by 720 on an unswitched
desktop. The first page showed game actions. A synthetic keyboard cycle
to settings and a pointer click back selected the intended pages. Pause
opened a map with its legend and tab bar. Separate gameplay readback
caught an inverted north badge and a player marker covered by another
blip. Check asymmetric symbols in both orientations and draw the player
last. For map dragging, reject a delta when either pointer sample lies in
the tab region. Clamp zoom before changing the centre to avoid drift at
the limit. These runs did not exercise physical input or establish native
driver parity. Local source, textures and captures remain private.

### Separate texture wear from sampling artifacts

Compare the same word at the same output height. Check RGB and alpha
inside solid strokes as well as along the outline. In one PC heading
atlas both varied inside the strokes. A private coverage mask with
uniform RGB removed the flecks while retaining the transparent counters.
Increasing scene multisampling alone cannot remove marks inside a glyph.
For small labels, compare a direct sample against grayscale coverage
averaged to display size. Inspect the result over both a road and water.
Watch for a second shadow pass and for adjacent letters touching.

A map archive can contain only terrain tiles. Check symbols, legend text
and the radar rim independently. In a separate-desktop DXVK capture a
256-pixel disc was bound while another HUD sprite remained 64 pixels
wide. Record the width of the texture selected for the actual draw.
Keep the derived font alive until the last sprite batch using it has
finished. Include a return to gameplay after navigating a preview page
in the test.

For shared symbols, check the moving radar, the pause chart and the
legend in one session. Trace the cache lifetime through every front-end
unload call. Some hosts visit this path every gameplay frame, so tying a
gameplay sprite cache to menu cleanup can trigger repeated decoding. In
a separate-desktop D3D9 test through DXVK 3.1.1 the bound player marker
was 56 pixels wide. Its independent switch passed off/on restoration.
That check does not establish that every mission marker appeared.

## Reproduction and publication boundary

With permitted local game inputs, inspect only the named texture's native
chunk and the two GXT entries. Compare dictionary length, all non-target
bytes, all alpha values and GXT changes before installation. Exercise the
installer against copies and compare original hashes after restoration.
Inspect the decoded final texture for repair seams before packaging.

The mod implementation, reconstructed game-derived artwork, complete text
dictionaries, release package and installation paths are withheld from this
public library. Their private implementation owner retains the source and
full validation. This note returns reusable methods and limits only.

Primary references: re3 contributors' pinned
[frontend](https://github.com/novawish/re3/blob/9a7fa478578beaba947ea867c15a25e411d641d8/src/core/Frontend.cpp),
[menu definitions](https://github.com/novawish/re3/blob/9a7fa478578beaba947ea867c15a25e411d641d8/src/core/MenuScreensCustom.cpp),
and [text loader](https://github.com/novawish/re3/blob/9a7fa478578beaba947ea867c15a25e411d641d8/src/text/Text.cpp).
Original GTA III artwork belongs to Rockstar. Consulted route:
[Dryxio reference catalog](dryxio-catalog.md).

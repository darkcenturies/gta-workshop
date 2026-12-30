# Reading SA-MP release numbers

When identifying a GTA San Andreas multiplayer client, record its full revision.
Two downloads described as `0.3.7` can contain different clients.

Use [Kalcor versioning](../docs/workshop/PRODUCTION.md#kalcor-versioning)
for current Workshop decisions. Historical releases show several choices
of spelling and scope.

## What the archive shows

The [archived SA-MP client index](https://github.com/Struptos/sa-mp-archive/blob/ebdc9a94467a51fce69fdd285cf26af9b858b457/README.md)
preserves these examples from Kalcor's SA-MP releases.

| Label | How to read it |
| --- | --- |
| `0.3.7` | Initial public installer in this line. Its filename omits a revision. |
| `0.3.7-R2` | Second revision in the same line. |
| `0.3.7-R3-0`, `0.3.7-R3-1` | Two distinct packages under R3. Keep the trailing number when identifying a file. |
| `0.3.8-RC1` | A release candidate. Keep candidates separate from published revisions. |
| `0.3.DL-R1` | Another line explicitly uses R1. The first suffix varies across lines. |

The [mirrored project announcements](https://hertanion.github.io/samp-mirror/index.html)
describe `0.2.2 R3` as an optional client update compatible with existing
servers. Later bases ran through `0.3a`, `0.3b`, `0.3c`, `0.3d`, `0.3e`,
`0.3x`, `0.3z` and `0.3.7`. The [download page](https://hertanion.github.io/samp-mirror/download.html)
lists a client at R5 and servers at R2. It identifies fixes and security
updates as reasons for a revision. Verify each component independently.

In the [preserved 0.3.7 announcement](https://breadfish.de/thread/214690-sa-mp-0-3-7-rc1-erschienen/?pageNo=1),
Kalcor explained that 0.3z needed attention while 0.4 was still premature.
The [0.3.8 test notes](https://breadfish.de/thread/245808-sa-mp-update-0-3-8-rc-4-0-3-dl-gel%C3%B6scht/)
opened testing early so server operators could plan for custom models.
The [0.3.DL announcement](https://breadfish.de/thread/241355-sa-mp-0-3-dl-r1-release/?postID=2300589)
reports a separate branch carrying the work from `0.3.8-RC4-4` into
`0.3.DL-R1`. A candidate need never replace the stable line.

These records establish no fixed revision cutoff or universal ordering
of letters. The playful [Kalver essay](https://kalcor.video.blog/2018/11/21/my-attempt-at-a-versioning-system/)
uses invented examples. Its authorship is unverified here. For actual
compatibility rely on dated announcements and tests of the exact builds.

## Applying the pattern to a mod

For a project with an existing `1.0` release, count that package as revision
one. Publish its first compatible correction as `1.0-R2` and the next as
`1.0-R3`. A new release line can start at `1.1`. Rebuilding privately,
rearranging source directories or updating documentation alone need not
advance the public revision.

For a patch named `Patch-Example-1.0-R2-1.0-R3.zip`, parse two complete version
labels. Splitting on every hyphen breaks the suffixes. Compare revision
numbers as integers so R10 follows R9. Verify the installed and target file
inventories by digest before applying a patch. Never select one solely from
the filename.

## Evidence and limits

The archive README at revision `ebdc9a94467a51fce69fdd285cf26af9b858b457`
was checked with GitHub CLI. Reproduce the lookup in PowerShell.

```powershell
gh api 'repos/Struptos/sa-mp-archive/contents/README.md?ref=ebdc9a94467a51fce69fdd285cf26af9b858b457' -H 'Accept: application/vnd.github.raw+json' |
    Select-String '0.3.8-RC|0.3.7-|0.3.DL'
```

The [public updater tests](https://github.com/darkcenturies/race-n-chase/commit/5911a6bc9cfac6648ab9e2b5dc3e7c60fec93dd6)
exercised a synthetic two-patch route from the unsuffixed base through R2
to R3, missing links, tampering and revision ordering. Those tests passed.
This example supports numeric bases and a single optional revision suffix.
Historical candidate labels and trailing package numbers are outside that
parser's scope. No SA-MP executables were downloaded, tested or redistributed.

## Checking a patch before publication

The [GTA III Windows x64 patch procedure](https://github.com/darkcenturies/race-n-chase/blob/5911a6bc9cfac6648ab9e2b5dc3e7c60fec93dd6/docs/PATCHES.md)
provides a second test with a real installation. The public 1.0 ZIP was
verified against its release digest and extracted twice. One copy supplied
the target inventory. The other received test saves, settings and a custom
mod. The updater read a local release feed and applied a preliminary 416,755-byte
`1.0` to `1.0-R2` patch in isolation. Four shipped files changed, six were
retired and all 66 game binaries and symbol files retained their hashes.
The separate updater executable changed.

A second test combined the same map correction with an input fix in one
optional module. The patch grew to 918,109 bytes. Five files changed,
six were retired and 65 game binaries and symbol files stayed identical.
Both tests targeted the same revision because the preliminary package
was never released. Discard its inventory digest from the update feed.
The final patch must point from the published base to the combined target.

Test unloading a module as well as loading it. In this example the
menu recorded the correct switch state, but subsequent keys stopped
reaching the game and closing the window left the process alive. Exercise
several off/on cycles with the renderer active, check the following menu
action, then verify that the process exits normally.

Compare every installed path with the target inventory, substituting only
the recorded personal files. All 1,833 expected paths and hashes matched,
including six test files. Resolve both shortcuts after the move. For a map
correction, also compare the active full-detail model, distant model and
collision records in each mode with the intended game source. Both modes
matched the classic Chinatown corner under Direct3D 9 via DXVK 3.1.1.
These checks do not establish full campaign compatibility.

## Updating after a download is withdrawn

Removing a release from the public feed can also remove the evidence a
patch planner uses to recognize an installed copy. Keep the original file
inventory digest in a reviewed updater. Check the installed files against
that inventory before authorizing an in-place update. If a direct patch to
the selected stable release is unavailable, download the verified full ZIP.
The download format should not decide where to install it. A version label
alone cannot authorize file removal.

In a [GTA III Windows x64 test](https://github.com/darkcenturies/race-n-chase/commit/19d3e6c2356e37bc6969be8d14870289ca7da792),
the test feed contained only R3. Separate installs from 1.0 and R2 both
matched all 1,826 files in the clean target after updating. Repeat with
a previously used profile. The Classic menu still listed an old provider
from a generated registration outside the installation. Use an isolated
Windows profile, verify its resolved cache path, and use the game's
session lock during cache changes. Check the original digest before
retiring a generated copy and retain edited files. Reopen the menu and
inspect the active catalog under Direct3D 9 via DXVK 3.1.1. The updated
test installation no longer listed the retired provider.

## Checking a source cleanup between releases

Keep the published tag and download checksums intact when reorganizing
the repository. Compare each compiler destination and its input file
contents before and after the move. Check upstream archive pins and
local patch files separately. Run tests against the sources staged by
the current build system. A test that still runs a retired generator
can pass while exercising code that no longer ships.

In the [Race'n'Chase source migration](https://github.com/darkcenturies/race-n-chase/commit/30023265feac8efbec0a217a6f62d86da5394ebe),
all 484 local input mappings retained their Git file contents across
1,318 total mappings. The native Windows x64 Direct3D 9 build and the
separate launcher module compiled. All 174 offline tests passed.
This check did not run a game session or certify a new player release.

When flattening a mod catalog, keep historical archive paths in the importer.
Check for duplicate names before moving registrations. Compare every moved
file with its original digest and check that all presets still resolve the
same identifiers. Configure the player without automation and verify that
the test controller is absent from the compiler inputs. The
[Open Beta cleanup](https://github.com/darkcenturies/race-n-chase/commit/97472bbe13fd7b71bfc94d63715e1dfb9d0fbec9)
retained the bytes of all 99 XML registrations. The native engine and
Open Beta binaries compiled for Windows x64 Direct3D 9. These were offline
checks.

### Which upstream changes reach the player?

Match the game branch first. The [GTA Extended branch guide](https://github.com/x87/gta-extended-2025/tree/771cd998eb15381bceb09602be8ea1f0dd1489e2)
identifies `master` as GTA III and `miami` as Vice City. Compare each
[pinned input](https://github.com/darkcenturies/race-n-chase/blob/3c2023484d224c5a2d5770d1720dac7105f2ec74/dependencies/dependencies.json)
with its intended branch. A repository's default branch may target another game.

For a reproducible GTA III example, take the file list from
[Hezkore's nine changes](https://github.com/Hezkore/hez-gta-re3/compare/4b9007403805304b0c8eeb1f87a40b46ac99b9eb...5f84f8d3f1ee1c7a81f82dd0b325726a69c96aaf).
Of eight changed paths, only `startoptions.cpp`, `startoptions.h` and
`skeleton.cpp` came directly from that input in this build. The
[gameplay file map](https://github.com/darkcenturies/race-n-chase/blob/3c2023484d224c5a2d5770d1720dac7105f2ec74/src/gameplay/sources.txt)
selects GTA Extended's `Automobile.cpp` and `Replay.cpp`. Updating only
Hezkore's archive would miss the vehicle implementation in the door timing
change. Review related files together and check local patches before testing
door movement at different frame rates. This was a source comparison only.

### Verifying a mixed-source update

The [GTA III Windows update](https://github.com/darkcenturies/race-n-chase/commit/7f8125cc6e6460770107ac22d60caeb445f1fc5e)
used Hezkore `5f84f8d` with GTA Extended `f8142f1`. It adapted the vehicle
and replay changes separately. Run `python tools/check_upstream.py` with
GitHub CLI to check each named branch. The [first hosted check](https://github.com/darkcenturies/race-n-chase/actions/runs/52189526154)
matched all four inputs. Repeating the comparison with the old pins flagged
the nine changes and identified the files supplied by the other fork.
Keep old downloads intact and verify a new archive before extracting it.
Clean and previously populated caches produced 1,520 identical staged files.

Run `python -m unittest tests.test_vehicle_doors` in Developer PowerShell.
Use the same initial hinge velocity and one second of simulated motion at
30, 60, 120, 165 and 250 FPS. Count hinge updates separately from drawing.
The R4 test at 165 FPS advanced the hinge 165 times. The revised test
advanced it 30 times at each rate and reached the same angle each time.
Verify the final pose on the first stationary tick and separately test
replay interpolation. These measurements use a stationary test car and
stand-ins for the clock and renderer.

In separate Windows desktops, the Win64 player on DXVK 3.1.1 reached
Classic, Demo and Story. Normal door opening and closing were visible
on Callahan Bridge. The test also loaded an older Story save and checked
53 switches in both directions in Demo and Story. The plain engine
reached gameplay on DXVK. Its native Direct3D 9 run exited before drawing.
These runs did not measure damaged doors or replay timing in live gameplay.

## Can one update serve multiple revisions?

Compare patch members by relative path and content digest. For each supported
starting inventory, take every file in the target inventory from the update
when present, otherwise from the starting build. Check the resulting digest
against the target. Derive removals separately for each verified starting
inventory. Never infer permission to delete a file from its absence in a ZIP.

In the [Open Beta R3 release](https://github.com/darkcenturies/race-n-chase/releases/tag/open-beta-win64-1.0-R3),
all seven entries in the R2 patch matched entries in the ten-entry 1.0 patch.
Using the larger patch, every one of the 1,825 target files matched from
both bases. The 1.0 inventory retired nine paths and R2 retired three.
This tests payload coverage. The R3 updater selected separate
archives by source inventory. A cumulative format needs compatible updater
metadata, a full-download fallback and installation tests from every base.

### Testing a cumulative update

The [Open Beta updater implementation](https://github.com/darkcenturies/race-n-chase/commit/63b3a57671132dc3c20067a005849394504e1d4a)
separates replaceable files from optional defaults. A manual update uses a
removal list for the installed revision. The updater derives the same removals
from the two inventories. Keep edited settings for retired mods outside the
loader's search path, since an INI alone can register a mod.

The 956,647-byte [R4 update](https://github.com/darkcenturies/race-n-chase/releases/tag/open-beta-win64-1.0-R4) upgraded
1.0, R2 and R3 to R4 through both paths. Each result had 1,823 exact matches
and one intentionally edited settings file among 1,824 target paths. The
test checked separate saves for Classic, Demo and Story. The automatic path
used a local release feed and isolated cache for the first pass.

Repeat the test against the published feed. The [R4 updater code](https://github.com/darkcenturies/race-n-chase/commit/c72f8cb95e31aee4e5b5031e6350951a536cf7a7)
upgraded 1.0 and R2 in a test harness. The Windows app upgraded R3 and
confirmed R4 on relaunch. All three downloaded the same update ZIP and
verified its digest. The first check immediately after publication still
reported R3. A normal retry returned R4. Verify the advertised version
before interpreting an “up to date” result.

Version the updater independently of the pack. An older client without
self-update support needs a one-time replacement. Test the handoff to a
newer client separately, including rollback if the new process fails to start.
The test client 1.0.4.0 replaced itself with the published 1.0.4.1 and
reopened. The new executable matched the release digest.

On an unswitched Windows desktop, a cross-desktop PrintWindow call produced
a blank capture. Starting the capture helper on the same desktop through
`STARTUPINFO.lpDesktop` and using `PW_CLIENTONLY` captured the updater.
Check the desktop of each replacement process and monitor the input desktop
throughout the handoff.

### When a revision replaces the executable

A revision number alone does not determine the download format. The
[Open Beta updater](https://github.com/darkcenturies/race-n-chase/blob/15372046501cfb9077086f439a9a9549ed07ff15/updater/GitHubReleases.cs)
rejects executable entries in manual update archives. For an engine change,
ship the full ZIP and the updater. Omit patch declarations. Keep the
updater's own version if the client bytes are unchanged. Publish the
SHA-256 of the uncompressed `engine/manifest.json` in the release description.
GitHub supplies a separate digest for the whole download.

In [Open Beta 1.0-R5](https://github.com/darkcenturies/race-n-chase/releases/tag/open-beta-win64-1.0-R5),
1,819 of the 1,823 files listed in the inventory matched R4. Only the player,
its matching symbols, the layout and the player guide changed. Check both ZIPs
by hashing each decompressed member. Verify the two layout hashes against
the new executable and symbols, then check the embedded inventory separately
since it cannot include its own digest.

Classic, Demo, Story and a prior Story save reached gameplay in the extracted
Windows x64 release on separate unswitched desktops using DXVK 3.1.1.
After publication, compare `gh release view open-beta-win64-1.0-R5 --json assets`
with SHA-256 hashes of both unauthenticated downloads. Both matched.
The shipped 1.0.4.1 updater's read-only `GitHubReleases.Find(false)` returned
the stable R5 ZIP, its expected size and both release digests. These checks
cover discovery and download integrity. No earlier installation was upgraded
in this test. Original game files, personal saves and local logs stay private.

### Distinguishing a download check from publisher verification

The Windows updater in R4 and R5 has the same SHA-256. A downloaded copy
matched the GitHub asset digest, while `Get-AuthenticodeSignature` reported
`NotSigned`. A successful antivirus scan does not verify a publisher.
Compare `Get-FileHash -LiteralPath $file -Algorithm SHA256` with the intended
release asset before attributing a warning to a revision. Browsers can
append a number to a newer download and leave an older file under the
original name. Check each copy without launching it.

[Microsoft's SmartScreen guidance](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)
explains why a trusted signature identifies the publisher but a new binary
can still trigger a reputation warning. No signed release was tested here.

### Checking the installation destination

Resolve the updater shortcut the player actually uses. Compare the target
executable's assembly version and SHA-256 with the published updater, then
verify the selected game's inventory separately. In a GTA III Windows x64
check, the local files matched their own inventory apart from allowed
settings and shortcuts, but the game executable differed from the release.
If build records confirm a newer private build, explain that in the update
prompt and leave it in place. Keep its original inventory and version.
An unknown hash alone cannot establish which build is newer.

When several shortcuts share an executable, compare the deployed profile
catalog with the proposed update. A release label alone cannot identify
the profiles a player supports. Review the exact files that would change,
verify unrelated catalogs stay byte-identical and test that the public
export rejects a mixed build. Test profile paths, launch arguments and
the compressed layout. A word such as `Alpha` in a vehicle name cannot
establish that a separate campaign is present.

[Open Beta updater 1.0.4.2](https://github.com/darkcenturies/race-n-chase/commit/7bc555b4bce384e776e6e717ab3965f86aee82f7)
recognized withdrawn GTA III Open Beta 1.0 and R2 inventories and updated
both test copies in place to R5. The Windows UI test for 1.0 used the live
feed. The R2 test used an isolated feed containing only the full R5 release.
Check for the same directory after installation, preserved personal files
and no extra game folder. A modified inventory blocked the Update action.
An explicitly selected empty directory stayed empty until Install was
confirmed. All 1,824 new files then matched the full ZIP.

Exercise these paths on a separate, unswitched Windows desktop. Include
the shell directories in the temporary user profile so the native folder
picker can resolve its root. Repeat with a file added before commit and
verify the updater leaves it intact. The Windows fixture tests cover this
race and rollback. Run them with
`python -B -m pytest tests/test_online_updater.py tests/test_update_engine.py tests/test_updater_preferences.py tests/test_self_update.py`.

When replacing only the updater, change its assembly version and release
metadata together. Check the release feed as read by the old updater as
well as the direct download. The first feed read briefly returned stale
metadata. A retry recognized 1.0.4.2 and the isolated 1.0.4.1 client
replaced itself and reopened. The R5 game ZIP retained its digest.

### Can a republished release replace this build?

Compare the installed inventory with the selected release before choosing
the download. A later publication date can belong to an older revision.
Check both listed and withdrawn starting versions. Treat R10 as newer
than R9 and an omitted revision as R1. Stop on conflicting labels,
unknown order or a different inventory under the same version.

For a development build, require an independently reviewed transition
in the selected stable release. Match both the source revision and the
installed inventory digest, require a newer target and reject duplicate
or conflicting approvals for that digest. A local receipt alone cannot
authorize replacement. Keep these approvals separate from published
inventories.

Exercise both a patch and a full download against one installation.
Stage changed files and keep any replacement executable in a separate
subdirectory so the staged files cannot form a working game. Verify them
before committing, put the player in place last and check rollback after
an interruption. Neither route needs a second playable directory.

In a Windows x64 GTA III Open Beta updater working tree based on
[9308a99](https://github.com/darkcenturies/race-n-chase/commit/9308a9906de707f58496df8999e8dbab27e9cdc1),
`python -B -m unittest discover -s tests -p test_online_updater.py`
passed 28 tests using local feed responses. The tests compared reviewed
withdrawn inventory digests directly and exercised installation with
synthetic listed releases. These checks cover the proposed updater
changes. They do not establish live deployment or game compatibility.

### Can the old updater read a new label?

Keep the public label separate from the machine value expected by an
installed reader. In the [Race'n'Chase Updater 1.1 example](https://github.com/darkcenturies/race-n-chase/commit/455658b8e30e020b05c86c613c211654a6999fa5),
the product version and title show `1.1`. The build verifies the mapping
to the four assembly fields. A separate line inside a multiline HTML
comment preserves the older reader's input in the raw release description.
Check the rendered text, raw feed and downloaded assembly independently.

Before renaming a download, check which fields installed clients read.
The [Windows x64 release](https://github.com/darkcenturies/race-n-chase/releases/tag/open-beta-win64-1.1)
changed the link text to `Download Race'n'Chase Updater 1.1` and kept
`Race-n-Chase-Updater.exe`, the version line and the manifest hash intact.
The release API returned the same asset IDs and SHA-256 digests after the edit.

Two Windows x64 tests used disposable copies on unswitched desktops.
A copy of updater 1.0.4.4 fetched the published R9 updater from GitHub,
replaced itself and reopened. Its digest matched the published asset.
Separately, the unmodified R9 reader recognized the new updater in
synthetic R10 metadata and rejected a preview. An R9 build using local
feed and download inputs then handed off to the real 1.1 test executable.
The title matched and the game check resumed. Neither test installed a
game. The second test does not establish a live R10 release.

Force window initialization to fail as well as process creation. If
the replacement acknowledges startup before reading settings, decoding
artwork and creating the window, the helper can discard the working
copy too early. The window failure test restored and relaunched the
previous updater. This check covers startup through window creation.
It cannot guarantee recovery from a later crash.

### Does the release candidate label reach the player?

Check each place that reads a version. The package builder and updater
both accepted `1.1-RC1`, but a menu filter still allowed only digits,
dots, hyphens and the letter R. That single check hid both the version
and the logo. [The menu fix](https://github.com/darkcenturies/race-n-chase/commit/9b3f0c234cf78b07508a4dfadd48d900d0fd8889)
adds C to the display filter. The package parser still rejects incomplete
labels, zero revisions and leading zeroes.

Test the normal download and the preview separately. Start from the last
stable installation. Check the version offered with default settings,
enable release candidates and check the new offer and download size.
After applying the update, compare installed files with the release
inventory and check the rendered menu. Turn previews off and verify that
the older stable version cannot overwrite the candidate. Keep a test
where the preview disappears from the feed, too.

In a [Windows x64 release test](https://github.com/darkcenturies/race-n-chase/releases/tag/open-beta-win64-1.1-RC1),
the published updater identified R9 as current until the tester enabled
candidates. It then offered 65 files for 21.5 MB. This was the sum of
the changed compressed members. A separate local upgrade requested
21,789,814 bytes including ZIP records. The live test read the ends of
the published archive separately and matched the local bytes. It stopped
before installation. The local tests applied the release to copies of R6
through R9 and checked every target entry, personal files and downgrade
protection. The extracted player showed the label in Story and Classic.

Test the move from `1.1-RC1` to `1.1` with an unchanged executable as well.
The [manual update test](https://github.com/darkcenturies/race-n-chase/blob/a9bde5079c7c2ae873e8c2695404d26c451bcf2c/tests/test_patch.py#L96-L107)
used synthetic archives. The patch included the revised layout, version
file and map, omitted the unchanged executable and listed no removals.
Run `python -B -m unittest discover -s tests -p test_patch.py` from the
repository root to repeat it. A separate [feed test](https://github.com/darkcenturies/race-n-chase/blob/a9bde5079c7c2ae873e8c2695404d26c451bcf2c/tests/test_online_updater.py#L371)
selected the stable release with previews both on and off. Check the
packaged player and live feed separately when publishing.

### Does each shortcut still reach the intended game?

Two shortcuts can share every mod selection and still need different
startup paths. Test the shortcut with no navigation input first. For
a direct start, confirm the expected mission is running and measure
horizontal movement after a walking input. For a title screen, check
that navigation changes the selection. A test that always presses Enter
can start the game successfully while hiding an unwanted menu.

Read the spawned character's geometry and texture names before changing
skins. Applying even the same skin can replace a failed initial model.
Then open Player Setup and check the preview and alternate choices.
[This GTA III example](https://github.com/darkcenturies/race-n-chase/commit/1c1b51db910fb7542c22f4ed7c8645564ea16aa3)
separates the launch decision from active mods and moves the character
check ahead of the first toggle.

For a map update, identify the model that actually wins at each distance.
Compare texture pixels across aliases, window UVs and vertex colours
independently. In [one Portland block](https://github.com/darkcenturies/race-n-chase/commit/1a7358c4847853193c2058b5fb50ae30e5b5cc08),
five wings shared a mesh. The distant model already used grey brick but
still had warm vertex colours. Check both models from fixed positions
in daylight and at night. A Windows x64 camera test using D3D9 through
DXVK at 1280 × 720 compared ten views at 15:35 and 22:35 before and
after the change. The street view from (911, −366, 16.4) towards
(941, −304, 29) showed grey walls and matching windows. This test
covered the map assets in an instrumented player.

### Measuring launch time after an update

Record setup, the first launch with an empty cache and later launches
separately. Match the renderer, resolution, data source, audio settings
and starting mode. Record the first window, renderer start, first frame
and first response to input for the same process. A responsive menu
and movement in a running mission measure different things. Report the
slowest repeat alongside the median. In one 720p DXVK test, the slow
repeat opened its window in 225 ms but took another 5.9 seconds to react
to input. Window timing alone would have missed the delay.

When moving work off the main thread, test a broken input and check
that it leaves no incomplete file or successful verification record.
Check that a later recipe can still read an earlier output and that
the second launch can reuse the verified files.
[These tests](https://github.com/darkcenturies/race-n-chase/commit/279d186d836753155bb18a06a637af2a5ac06241)
also distinguish a bundled skin from an imported bitmap. An installer
can change a bundled file's date without changing the skin.

# Native build and validation methods

Use this guide to plan a build in your project's source repository. Follow that
project's actual recipe and dependency pins; this library ships defined tooling but no mod source or SDK checkout.

## Establish the target

Record game/version, executable hash and architecture. For classic GTA SA PC
native plugins, select an x86 Windows toolchain matching the chosen SDK and
project. Record compiler, Windows SDK and dependency revisions. An ASI is a
DLL loaded through an ASI loader; a file extension alone proves no compatibility.

## Prepare and build

Use the project's documented prerequisites, pinned dependencies and build
configuration. Initialize required submodules in that project. Build the
smallest affected target without installing it. Keep the command, revision,
diagnostics and artifact identity in the finding record.

Check ABI assumptions separately: calling conventions, class layouts, field
offsets, hook signatures and load addresses. SDK declarations and compiler
success do not establish correctness against a different executable profile.
See [SDK references](PLUGIN_SDK.md) and [research workflow](RESEARCH_WORKFLOW.md).

## Can a Windows re3 plugin run on Android?

A Windows x64 ASI needs a compatible Windows host. For a native
[Android ARM64 build](https://developer.android.com/ndk/guides/abis),
test the plugin source, data layout and renderer separately. A working
menu in another re3 port says little about a mod's graphics or save files.

### Check the data that crosses the boundary

On 30 December 2026 a GTA III re3 feasibility check used Clang 20.1.3
on Windows. These PowerShell commands need no game files or target headers.

```powershell
foreach ($target in 'x86_64-pc-windows-msvc','aarch64-linux-android26') {
    Write-Output $target
    '' | & $clang --no-default-config "--target=$target" -dM -E -x c++ - |
        Select-String '__SIZEOF_(LONG|POINTER|WCHAR_T)__'
}
```

Set `$clang` to the path of a Clang C++ driver with both targets.
The compiler reported these sizes in bytes.

| Target | Pointer | long | wchar_t |
| --- | ---: | ---: | ---: |
| Windows x64 | 8 | 4 | 2 |
| Android ARM64 | 8 | 8 | 4 |

A locally supplied effect compiled after an export declaration change.
Reading its returned data in ARM64 CPU emulation (Unicorn 2.1.4) exposed
an error. Two consecutive 32-bit shader words stored as `unsigned long`
started eight bytes apart. Check the bytes at the consumer, use fixed-width
fields for fixed-width formats and check text encoding separately.
Correct packing still leaves Direct3D shader programs to adapt to the target
renderer. The private implementation, inputs and runtime files are withheld.

### Inspect every native library

The [Android Evolved fork of re3](https://github.com/codepdbh/re3-android-port-evolved/blob/0219ec7dfc9a823afeab8a7cca6a7e1c6899e8cd/README.md)
reports touch gameplay on one extensively tested device. Its warning about
16 KB pages prompted a check of the five
[ARM64 libraries at that revision](https://github.com/codepdbh/re3-android-port-evolved/tree/0219ec7dfc9a823afeab8a7cca6a7e1c6899e8cd/android/launcher/app/jniLibs/arm64-v8a).

Python 3.11.8 `urllib.request` fetched bytes 0–4095 of each raw file
with an HTTP Range request. All five returned 206. Check for little-endian
ELF64 and AArch64, then confirm that the entire program header table fits
in the response before inspecting each `PT_LOAD` entry. With permitted
local copies, `llvm-readelf -lW` also shows these fields.

| Library | Alignment of both load segments | (Virtual address − file offset) mod 16384 |
| --- | ---: | ---: |
| libSDL2, libmpg123, libout123, libsyn123 | 4096 | 0 and 4096 |
| libopenal | 65536 | 0 and 0 |

Four libraries need attention for 16 KB pages. OpenAL passed this header
check. Follow [Android's page size guide](https://developer.android.com/guide/practices/page-sizes)
to check the final libraries, APK packaging and a device separately.
No APK was built, installed or run in this investigation. The reference
files were inspected for metadata only. Check reuse terms independently.

### Offer a separate Android download

Check the download page and the desktop updater independently. In the
30 December review, the updater filtered assets by platform and file type.
The desktop buttons used [GitHub's latest release links](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases).
An Android-only release marked latest would leave those buttons pointing
at a release without the desktop files, even if the updater ignored it.

For independent releases, link the APK by tag and keep the desktop
release marked latest. The [GitHub CLI](https://cli.github.com/manual/gh_release_create)
documents `--latest=false`, also confirmed with `gh release create --help`.
Check both download links and the platform each updater selects.

For [direct distribution](https://developer.android.com/distribute/marketing-tools/alternative-distribution),
provide a signed APK. Keep the application ID and signing key stable,
raise the version code and [test an in-place update](https://developer.android.com/google/play/app-updates)
with an existing save. Confirm that settings and imported game data
survive the update. Check a fresh installation separately with permitted
inputs. This was a release configuration review. No package was published.

## Report separate validation gates

| Gate | What it establishes |
| --- | --- |
| Dependency/provenance review | Exact inputs and applicable terms |
| Compilation/linking | The selected source builds with that configuration |
| Focused tests | Behavior covered by the executed fixtures |
| Package integrity | Expected files and a readable package |
| In-game checks | Only the exercised target, scenarios and mod combination |

Record skipped and unknown gates. Do not install or deploy merely to validate
documentation. Build recipes and releases stay with the implementation project;
return reusable methods, actual checks and limits using the
[finding template](../research/finding-template.md).

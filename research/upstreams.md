# Pinned upstream references

These references identify the inputs used in prior research. They are links, not vendored copies or a blanket redistribution license.

| Reference | Recorded revision | Recorded terms |
| --- | --- | --- |
| [gta-reversed](https://github.com/gta-reversed/gta-reversed) | 5fad52b946689dd6c93f5de3bc79ee965a08fb14 | No license recorded; consult/cite, do not copy under this project's BSD license. |
| [SA-MP reference](https://github.com/dashr9230/SA-MP) | cd3ec8b7ba297ca02402c7f22699dfd5e72e20bd | No license recorded. |
| [SAMP-API](https://github.com/DarkP1xel/SAMP-API) | 0d43a3603239f2f4bc65b8305ffc72177386cc29 | MIT; verify upstream notices at the revision. |
| [samp-re](https://github.com/constersuonsis/samp-re) | 6aade65394929c008d43e43a035cda6ec30c44a9 | GPL-3.0; verify upstream notices at the revision. |

Commercial game data remains a local prerequisite. Exact-version data and binary hashes matter: similarly named packages can contain different inputs.

## Additional evaluation references

The [Dryxio review](dryxio-workflow.md) catalogs Ghidra Bridge, ReAgent, plugin-sdk-sa, the two R5 reconstruction projects, Ariane, GTA Scout/Flow, CLEO AI, MTA Neon and SkyGfx. [dryxio-upstreams.json](dryxio-upstreams.json) records the full commits reviewed on 2026-09-30 and immutable documentation links. These references were not inputs to the existing archive and do not change the pins above or the plugin-sdk submodule. Proposed uses remain unevaluated locally.

## Can a San Andreas project run the game independently?

For San Andreas PC 1.0, record which executable runs, which game data it reads
and where testing stopped. Several projects use the name reSA. A Windows
package, a run under Wine and a mission played on Windows answer different
questions.

On 2026-12-29 a review of upstream documentation and GitHub release metadata
found the following evidence. These are upstream reports.

- [Almamu/sa_modern](https://github.com/Almamu/sa_modern/blob/4693964c06a197d02e485c07c40c0c330e8b4d9e/README.md)
  builds its own Windows executables. [Version 0.4.0](https://github.com/Almamu/sa_modern/releases/tag/v0.4.0)
  lists x86 and x64 packages and scripts compiled from source. Its
  [mod interface notes](https://github.com/Almamu/sa_modern/blob/4693964c06a197d02e485c07c40c0c330e8b4d9e/docs/companion-mod-interface.md)
  explain how to check the build against its symbols before using them.
- [Polarrrris/reSA](https://github.com/Polarrrris/reSA/blob/8fcf1fc51feed9c9c0913f52df0581d160cf8e42/README.md)
  uses sa_modern game code and librw-vulkan. The
  [test release](https://github.com/Polarrrris/reSA/releases/tag/v1.0-test1)
  records Windows testing under Wine only. Separate Linux/Vulkan reports
  describe [driving](https://github.com/Polarrrris/reSA/issues/2) and
  [following a moving mission marker](https://github.com/Polarrrris/reSA/issues/3).
  They establish neither mission completion nor native Windows coverage.
- [pedrokilo/ReSA](https://github.com/pedrokilo/ReSA/blob/d9b2031e99aaaa4ba991c63fdaa2c3c2117bb2e7/README.md)
  reports a standalone save load and over five minutes running. The first
  full mission and a save round trip were still open in that report.
- [ghosty2004/sa-engine](https://github.com/ghosty2004/sa-engine/blob/da48049642e56ae5506b025003ed3b5b4b1182f4/README.md)
  describes a Rust implementation with Linux free roam and the opening
  sequence through the drop-off. Check later missions individually.

To repeat the package check with GitHub CLI 2.96.0, compare the asset names
and the testing qualifications in the release bodies.

```sh
gh api repos/Almamu/sa_modern/releases/tags/v0.4.0 --jq '.body'
gh api repos/Polarrrris/reSA/releases/tags/v1.0-test1 --jq '.body'
gh api 'repos/Almamu/sa_modern/releases?per_page=3' --jq '.[] | [.tag_name, .assets[].name]'
gh api 'repos/Polarrrris/reSA/releases?per_page=3' --jq '.[] | [.tag_name, .assets[].name]'
```

Use the tag endpoint for asset names once newer releases displace these tags.
The first two repositories identify GPL-3.0 terms. Check each revision and
dependency separately. No game data, source or binaries are redistributed
here.

### Native Windows check of Polarrrris/reSA v1.0-test1

On 29 December 2026 the released Windows x86-64 executable ran on native
Windows with Vulkan 1.4.357, an RTX 5070 and SDL 2.32.10. The executable's
SHA-256 was `1a58a1f1790130cab8ddb493d0400dcdaf3f14dfb5390f54d52c34bee79c1b94`.
The original opening rendered. A separate disposable script test reached
on-foot control, vehicle entry and driving. These checks cover one machine
and renderer. Mission completion, save compatibility and external native
plugin support remain unverified.

To repeat with your own PC data, use a separate desktop and verify that
the window stays there. Launch `gta_sa.exe --data <staged-directory>` with
`GTASA_USER_DIR` pointing to an empty writable directory, `GTASA_RENDERER=vulkan`,
`GTASA_PORT_WINDOWED=1` and `GTASA_PORT_PLAY=1`. Set `GTASA_PORT_TEST_PAD` to an
empty text file before launch. Append LF-terminated commands while running.
For example, `screenshots 580 C:/capture/m%d.ppm` recorded consecutive frames
in an existing directory. The [SDL input reader](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/port/linux/platform/window_sdl2.cpp)
also accepts `key W 1` and `key W 0` for a press and release. Check movement
in the captured frames. A log of key events alone cannot confirm control.
Keep the capture outside the installation. At 1280 by 720 these frames
take about 1.5 GiB. Game data, custom scripts and captures remain local.

### Checking a custom map on the Windows Vulkan port

A separate native Windows x64 build of the same tag, using LLVM MinGW
20261215 and SDL 2.32.10, exposed two independent failure modes.

* The [text IPL loader](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/src/Game/Core/FileLoader_overlay.cpp#L1064-L1067)
  reserves 4096 entity pointers. Include related streamed placements in
  that total. The [insertion](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/src/Game/Core/FileLoader_overlay.cpp#L2143)
  increments the index without a local capacity check. An oversized file
  produced file-open errors later in startup. Splitting the placements
  into smaller IPLs cleared those errors. Keep each LOD reference with its
  target and remap indices within the new file.
* A road loaded with collision triangles but the vertical ground query
  missed and the player fell through. The [building pass](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/src/Game/Core/FileLoader_overlay.cpp#L1174-L1176)
  calls [SetupBigBuilding](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/src/Game/Core/Entity.cpp#L1235-L1241)
  for a model with LOD children or an effective LOD distance over 300.
  This disables collision. With unchanged geometry, changing the test
  road distance from 380 to 280 restored a ground hit at the expected
  height. Check the effective value under the intended display settings.
  Repeat with the character standing, entering a car and driving.

The upstream [embedded framework revision](https://github.com/Almamu/gtasa-multiplatform-modding/blob/af93ee4125d72ca2d5af43bb07910b85184fb645/README.md)
only bootstraps. Check the actual submodule revision before using later API
documentation. For scripts, compare the dispatch cases as well as command
names. For example, [CREATE_COLLECTABLE1](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/src/Game/Control/script3.cpp#L1093-L1098)
reads three parameters and returns without creating a pickup. Verify a
pickup by collecting it and checking the resulting state change.

### Diagnosing flicker and missing models

Follow-up on the same Windows Vulkan build, 29 December 2026.

* Compare placements at full detail with distant proxies disabled. A prefix-only
  LOD filter missed five island meshes whose names contained the marker later.
  They occupied the same space as streets. Check identical placements and
  coincident, same-facing triangles in world space with cyclic indexing.
  Keep opposite windings, different surfaces and shared mesh instances under
  review. A normal map pass cannot distinguish every intentional decal.
  Independently check mip levels during a slow pan. Single-resolution opaque
  textures can shimmer even when depth is correct.
* Preserve time windows and the draw-last, additive and depth-write flags
  where the source and [loader](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/src/Game/Core/FileLoader_overlay.cpp#L452-L474)
  agree. A test that added 22 timed objects crashed in AddTimeModel. The
  [time model pool](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/src/Game/ModelInfo/ModelInfo.h#L38)
  has its own 169 slots. Replacing an equal number of unused timed entries
  in an isolated replacement world restored loading. Replacing ordinary
  entries alone could not free these slots.
* In vehicle tests, inspect the front-right wheel hierarchy and measure
  tire contact on the actual road. A donor wheel scaled to its old external
  wheel convention sank into the road. Native sizing and the original paint
  palette corrected contact and colour in the sampled view. A matching
  numeric colour index can refer to a different RGB value in the other game.
* Test animation and camera origins separately. Applying a one-unit actor
  offset to the camera as well put faces below the frame. Preserving the
  authored camera origin while applying the offset only to the cast restored
  framing. Check at several times and through a skip back to player input.
  A texture lookup count cannot establish framing or timing.

These are isolated loading, native rendering and input checks. Full map
coverage, all lighting conditions and general mission compatibility remain open.
No private art, scripts, character data, recordings or integration code included.

### Verifying a secondary effects renderer and game audio

The following checks used the same Windows Vulkan build family and an
unswitched test desktop.

* Registration proved that a module loaded. It gave no evidence of a rendered
  frame. For an effects provider with a separate graphics API, check the
  device, camera and depth handoff. Query the cloud result after background
  generation and before the final resolve clears its per-frame flag. Sample
  the resolved target at several times, then compare the same camera and hour
  in the main game with the effect enabled and disabled.
* A native D3D9 device returned `0x8876086c` on this desktop. The same
  single-sample, unpresented target through a local DXVK build returned sky
  pixels. The foreground renderer still used Vulkan. A depth buffer for the
  sky alone is insufficient to validate shadows from world geometry.
* Passing a screen quad directly between D3D9-style coordinates and Vulkan
  softened fine details in this port. In the first attempt a four-pixel mean
  predicted the captured image better than the reference. Offsetting texture
  coordinates by half a source texel restored single-pixel detail. Recheck
  this convention before applying the adjustment on another backend.
* For [the OpenAL implementation](https://github.com/Polarrrris/reSA/blob/f04143bc76efb45544670320554c53a0daa906cd/port/linux/audio/dsound_openal.cpp),
  test the exact callback-buffer extension. One 1.21 library offered only
  the experimental name. OpenAL Soft 1.24.3 exposed the required extension
  and supported a 48 kHz stereo wave writer for isolated tests. Separate
  startup from driving when measuring output. In one custom startup sequence
  the loading-screen fade left effects at 0.04 even while the menu volume
  was set to 60 out of 64. Checking the mixer exposed the cause.
* After a map conversion, verify that streamed pickup models have valid
  collision bounds before object creation. Testing a parked collectible
  missed a failure that a pedestrian cash drop exposed. A targeted creation
  and collection check exercised the missing-bounds case separately.
* For a particle palette conversion compare each affected RGB triple against
  the original, normalize the channel ratios together when the target uses
  unit multipliers, and check unrelated emitters sharing a material.

These observations apply to the pinned Windows experiment. No other build,
save round trip or full campaign was verified. Private inputs, implementation
and captures remain with their owner.

### Checking world depth and shadow placement

The same Windows Vulkan experiment captured the opaque world before water
and the HUD. Both a 1280 × 720 single-sample frame and a 2560 × 1440 frame
with 4× MSAA used `R16G16B16A16_UNORM` colour and `D24S8` depth. Each
produced a 1280 × 720 top-down BGRA8 image and a matching plane of
floating-point depth values. The centre of the same opening view read 0.99940658
in both runs. The lighting differed, so this checks one depth sample only.

* Resolve colour before resizing. For depth, select the nearest covered
  surface at each sampled pixel. With near at zero and far at one, use the
  minimum across samples. Keep depth in projection space until reconstructing
  distance with that frame's camera. Flip both planes together.
* Place the camera where a nearby moving object crosses a sunlit road
  against a distant skyline. Check that the silhouette follows the colour
  edge during a pan. Keep the eye, view direction, clip planes, weather
  and clock fixed for a comparison with shadows disabled.
* Render caster depth from the light's direction. Snap the orthographic
  camera to shadow texels and account for changes in the viewer's origin
  when reusing a map. Restore the main camera's depth before compositing.
  The test recorded static draws in three 1536 × 1536 shadow maps and
  moving geometry in the nearest map. Submission counts alone cannot
  establish shadow alignment, temporal stability or frame cost.

### Diagnosing horizontal lines on a road

With the same Vulkan port at 2560 × 1440, lines stayed on the same screen
rows when the camera turned. They appeared when a secondary lighting pass
read a 1280 × 720 depth image. Both runs kept 8× MSAA, smooth gradients
and vertical sync enabled, with FXAA off. The opening centre depth still
matched, so checking one pixel missed the fault.

* At half size, a destination pixel centre maps exactly to a boundary
  between source rows. Flipping the vertical coordinate in floating point
  and truncating it can alternate which row wins. On a flat slope this
  changes the spacing between samples from two rows to one or three.
  Normals reconstructed from these differences can produce visible stripes.
* Test a linear depth ramp first. For each of 720 row centres, multiply
  by the negative single-precision reciprocal of 720 and add one with a
  single rounding. Multiply by 1440, truncate and compare with a regular
  two-row step. Estimate the local slope on whichever side has the smaller
  second difference, choosing the next row on ties. Upsample the absolute
  slope error linearly at pixel centres. This predicted the final dark
  stripe centred on rows 1070–1071, counting from zero.
* In a fixed view, capture the same road with the pass enabled, disabled
  and enabled again. Here the captures were scheduled at 12.5, 14.7 and
  17.3 seconds after launch. For columns 1880–2364 and rows 808–917,
  average RGB across each row and take the second difference of both
  that signal and the prediction. Pearson correlation was −0.93 at half
  size, +0.05 with the pass disabled and +0.08 with a full-size integer
  texel fetch. The second difference of row brightness had a standard
  deviation of 0.91, 0.31 and 0.29 respectively on an 8-bit scale.

These are image checks using Python 3.11.8, Pillow 13.0.0 and NumPy 1.26.4.
Changing resolution and addressing together leaves the performance cost
and the effect of integer addressing alone unmeasured. For a smaller
target, test an integer mapping with a consistent choice of source row.
Startup waits and total tick counts under concurrent GPU load cannot
establish steady frame times. Captures and integration code remain private.

### Timing a frame that crosses two graphics APIs

The same Windows experiment used Vulkan for the main camera and D3D9 for
an offscreen effects pass. To locate delays, time each handoff separately.

* Check actual dimensions and sample counts on both sides. At 2560 × 1440,
  one resolved colour image and one depth image at four bytes per pixel
  each total 29,491,200 bytes. That figure describes the payload. It says
  nothing about how many times the data moves.
* Use a monotonic clock on the game thread. Record the time until the
  second API makes the result readable separately from the time spent
  copying those pixels. A short draw call can leave work in the queue.
  Waiting for pixels may then include earlier draws and scheduling delays.
* Keep the camera, game clock, weather and input sequence fixed. Reserve
  repeated screenshots for a separate visual check. Choose the sampling
  window in advance and investigate long frames separately.
* Trace the counter behind the rate display. In this build the `fps` line
  in `osw_linux.cpp` (line 1862) uses `CTimer::m_FrameCounter`. It counts
  simulation steps. The simulation can stay near 30 steps per second while
  the renderer draws several frames between steps.
* To estimate average rendered frames per second, take two captures in the
  same run after warmup. Subtract the hosted renderer's frame index at the
  first capture from its index at the second. Divide by the seconds between
  the two files' last-write timestamps. Use a long interval and check that
  the counter did not reset. This estimate includes capture overhead and
  cannot establish how many frames reached the display.
* For comparisons across renderers, record the eye position, forward
  vector, time of day and visible street landmarks after the camera settles.
  A stationary player can face a wall in one opening and a long road in
  another. Compare a frame from each timed interval and record differences
  in traffic, weather and visible geometry.
* Test each renderer with the effect disabled and enabled at the same
  sample count. Then change only the sample count on the renderer that
  supports it. Verify the live effect switch and inspect the output. A
  loaded graphics module can remain present when its effect is disabled.
  Check both the frame limit and the final presentation mode after startup.
  In a local test the first uncapped request still had a 300 FPS limit in
  the display settings. Turning off vertical sync alone left that limit in
  place.
* Subtract mean milliseconds per rendered frame within each matched pair.
  Log competing game processes throughout the interval, including their
  start and end times. Discard overlapping samples. A busy interval before
  the game opens can affect startup time without overlapping the sample.
  A queue wait inside a scene capture includes work submitted earlier.
  Assigning its full duration to the copy would overstate the transfer cost.

Three 23-second runs skipped the same two scenes and held the same daytime
road view at 2560 × 1440 with 8× MSAA, vertical sync on and FXAA off.
Background GPU load changed after the first run, so the baseline was
repeated immediately after the candidate. Taking the median of the last
ten one-second rate reports in each run gave 29.85 simulation steps per
second for the candidate and 27.35 for the repeated baseline. The first
baseline had measured 24.2. The baseline drift exceeded the gap between
the paired runs. These reports cannot establish a rendering speedup.

Only the candidate recorded individual phases. Six complete batches of
48 frames fell inside the comparison window. Their mean elapsed times per
frame were 14.6 ms for scene capture and preparation, 0.01 ms for target
setup, 5.0 ms for input upload, 2.7 ms for draw submission, 7.4 ms waiting
for readable pixels and 1.5 ms copying the result. The last timestamp
preceded the return upload and presentation.

These wall times include queue delays. A 467 ms startup frame in the
repeated baseline included 442 ms waiting on the render queue, with no
reported streaming reads or pipeline builds. Different instrumentation
and variable load prevent attributing the change in simulation rate to
the transfer alone. Repeat both orders with identical timing and controlled load.
Use GPU timestamps to investigate device costs.
The measurements are local observations. Captures and raw logs stay private.

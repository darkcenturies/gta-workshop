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

This record is proposed on a documentation branch. It is not merged,
released or deployed.

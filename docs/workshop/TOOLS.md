# Shared production tools

[Field guide](PRODUCTION.md) · [Mapping](MAPPING.md) · [Source](../../tooling/source/workshop/production) · [Registry](../../tooling/registry.json)

Use this directory as the implementation for the recurring steps below.
Edit a method and its original synthetic regression here. Consumers keep
their own profile names, local settings, assets, engine integration and
target-specific acceptance checks. Use only inputs you have permission to
process. Examples assume Python 3.11 at the repository root with the
[tooling requirements](../../tooling/requirements.txt) installed.

## Plan a review

```powershell
python valkyrie.py list --search production/
python valkyrie.py run workshop/production/review.py -- --target Control --target Trial --area photosculpture --area sound
python -m unittest tooling.source.workshop.production.test_production tooling.source.workshop.production.test_surface tooling.source.workshop.production.test_preview tooling.source.workshop.production.test_seats
```

Omit the area for the complete plan. Each target gets a separate observation
table. A photosculpture review also covers characters and animation. Call
`review.report` with a mapping of target names to local instructions, chosen
areas, the Workshop revision, optional local links and regression names.
The resulting Markdown has no implied approvals.

For an existing offline job board use `review_queue.py` with an explicit
`--studio page.html`. This parser expects a script containing
`const D={"jobs":[["A01 Quay","Next","art","check"]]}`. Each job has a unique
uppercase letter prefix and digits. Export and review only the changed rows.
Keep the exact CSV header `code,status,owner,next`. Blank values preserve the
source. An update creates a new file. Browser state is separate.

```powershell
$queue = "tooling/source/workshop/production/review_queue.py"
python $queue --studio page.html export jobs.csv
python $queue --studio page.html update jobs.csv --dry-run
python $queue --studio page.html update jobs.csv --output reviewed.html
```

## Measure stills and sound

Save markers as a JSON array, for example
`[["eye",[42,18],[44,19]],["chin",[53,72],[54,72]]]`. Use unique integer
pixel centres in each original image from the top left. The first pair
references the source. The second refers to the candidate.

```powershell
$measure = "tooling/source/workshop/production/measure.py"
python $measure stills reference.png candidate.png markers.json
python $measure stills reference.png candidate.png ten-points.json --palette
python $measure audio dry.wav
python $measure audio mix.wav
```

The report includes hashes, RGBA samples and candidate minus source RGB.
Use matching colour encodings and cameras. Different sizes suppress pixel
distances. Palette mode requires ten or more distinct opaque points. Include
untreated areas. PCM16 WAV reports give duration, sample rate, per-channel
peak, RMS and full-scale sample count. Listen to the result at matched level.

### Test the wall before scoring the view

The [façade helper](../../tooling/source/workshop/production/facade.py)
accepts arrays. Import it at the repository root. This fixture uses two
ledges eight units apart and alternating black and white columns.

```python
import numpy as np
from tooling.source.workshop.production import facade

v = facade.course_v([12, 8, 4], upper=12, lower=4, row=109, size=128)
assert v[2] - v[0] == 1
a, b, c, d = (0, 0), (1, 0), (1, 1), (0, 1)
assert facade.check_pane([[a, b, c], [d, c, a]], (0, 0, 1, 1)) == 1
rgb = np.zeros((6, 6, 3), dtype=np.uint8)
rgb[:, ::2] = 255
print(facade.block_errors(rgb, 255 - rgb, np.ones((6, 6), dtype=bool)))
```

Pass one small connected pane at a time and its independently recorded
`(u_min, v_min, u_max, v_max)`. The helper checks area, bounds and triangle
overlap in normalized coordinates. A duplicate triangle can hide a hole of
the same area. Shared edges and reversed winding are legal for this UV test.
Check culling on the mesh separately. Exclude mirrored stacks and intentional
cutouts or split them into separate rectangular islands.

The example gives errors of 255, 0 and 51 channel levels for widths 1, 2
and 5. The middle score conceals a complete stripe reversal. A masked scale
with no complete square returns zero samples and `None` for error. Crop
large captures before constructing the 64-bit summed-area tables. Run
`python -m unittest tooling.source.workshop.production.test_production.Facade`
for bounds, overlap, winding, mask and repeat cases.

## Fit a photograph

```python
from math import radians
from tooling.source.workshop.production.photosculpture import Trace

camera = Trace(radians(40), radians(10), 900, 200, 150)
for depth in (-0.03, 0.03):
    point = camera.point(128, 84, depth)
    print(point, camera.project(point))
```

Angles use radians and scale uses pixels per model unit. Both solutions
project to the same point. Use a withheld view to evaluate depth. This
orthographic helper fixes model X and solves Y and Z. It rejects a camera
that cannot constrain those coordinates. Keep the actual landmark table,
Blender object names, hair silhouette and donor choices in the consuming project.

## Edit native assets

Import libraries from `tooling.source.workshop.production`. Work on bytes
from permitted files and write results to a new location. Confirm the
format before conversion. Reopen every export and compare it to its control.

| Module | Contract | Check after export |
| --- | --- | --- |
| `convert_classic_rig` | Read chunks and frames, convert supported skinned models using a local rigid donor, adapt dictionary headers | Bind axes, frame order, weights, D3D raster compatibility and original UVs |
| `character_mesh` | Read non-native geometry and material names, replace selected geometry, update bounds and rebuild BinMesh | Verify seams, unedited chunks, indices, normals and bounds |
| `animation_retarget` | Read ANPK and ANP3, sample and convert using source and destination skeletons | Check root translation, track masks, inverse quaternion convention and key times |
| `vehicle_pose_fit` | Refit supported seat tracks and preserve hand paths through coupled arm adjustments | Compare steering contact, bone lengths, headroom and both passenger roles |
| `preview_materials` | Apply decoded DragonFF material groups only when face multisets and material slots agree | Check imported eye and glass materials before repainting |
| `surface_properties` | Patch the supported RW 3.3 geometry and material coefficients | Check version rejection, plugin bytes and repeated application |
| `collision_geometry` | Remove collapsed and near-zero-area float32 faces in classic COLL records | Inspect removed triangle IDs, surviving winding, surface flags and actual driveability |

For example, `clean_faces(data)` returns a new byte sequence and a mapping
from record names to removed face indices. Its relative area threshold is
specific to float32 collision precision. It cannot repair an open surface.
Seat offsets in the example are authored fits. Calibrate for each new rig.

## Generate and align dialogue

Use an original authorized synthetic performance. Keep the actual references,
model files and dialogue external. The optional generator requires a local
Qwen3-TTS model, qwen_tts, a supported CUDA Torch setup and SoundFile.
Review the [upstream voice design and cloning contract](https://github.com/QwenLM/Qwen3-TTS#voice-design-then-clone).
Use a configuration like
`{"scenes":[{"id":"scene1","lines":["Doors open.","Step back."]}]}`
and a reference record with exact `text` and optional `direction`.
Use a fresh output directory for each audition. File manifests are written
in each scene directory. Do not mix revisions in one output folder.

```powershell
$tools = "tooling/source/workshop/production"
python "$tools/speech.py" --config scenes.json --reference approved.wav --reference-json reference.json --model $localModel --output takes
python "$tools/pace.py" --voices takes --output slower --ffmpeg $ffmpeg --tempo 0.9
python "$tools/subtitles.py" --voices slower --report words.json
```

Use `--voice-design` with an appropriate design model and a direction for
auditions. For production use the approved synthetic voice and matching
transcript with the Base model. Generate continuous scenes. The optional
pace step uses FFmpeg with Rubber Band support and mono 24 kHz PCM16 input.
It drops obsolete cues. Choose tempo for the performance. The permitted
range here is 0.6 through 1.0.

Transcribe the actual final WAV. The report's `lines` array needs one row
per take with `scene`, `file`, `expected`, `audio_sha256` and `words`.
Each word needs `word`, `start` and `end` in seconds. Supply the digest
to detect a changed recording. Legacy reports without it cannot prove take
identity. This English aligner normalizes punctuation and the numeral 20.
It rejects mismatched words and updates scene manifests in place after
validation. Replay lines with effects, music and subtitles before acceptance.

## Reuse a revision

Pin a reviewed Workshop commit in a consuming project. Refer to the source
directory in an existing checkout at that revision. Validate the selected
files against the pin and run the synthetic tests before updating consumers.
Keep caller-specific recipes and tests downstream. A generated review or
offline utility is an output. Submit corrections to the shared source.

Original helpers use the [local MIT notice](../../tooling/source/workshop/production/LICENSE).
The ANP conversion preserves Dignity's BSD notice and upstream attribution
in the source. Third-party dependencies and user inputs retain their terms.

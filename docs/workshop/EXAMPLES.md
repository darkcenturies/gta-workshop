# Worked reference routes

The synthetic tool examples below have executed checks. The later project routes
explain methods and do not claim newly executed builds or gameplay tests. Consult [the catalog](CATALOG.md) and
[agent requirements](../../AGENTS.md).

## Run public tools with synthetic inputs

From the workshop root, use Python 3.11+ and the example dependencies:

```powershell
python -m pip install -r tooling/requirements.txt
python valkyrie.py demo valkyrie-collision
python valkyrie.py demo valkyrie-content
python valkyrie.py demo valkyrie-signal
```

| Executed route | Published functions exercised | Expected result |
| --- | --- | --- |
| Collision comparison | [CADB comparison](../../tooling/source/workshop/tools/compare-cadb-models.py) | Synthetic old models 1/2 and new 2/3: missing 1, added 3 |
| Original content generation | [Tone generator](../../tooling/source/phone/valkyrie-asi-suite/valkyrie-phone/tools/generate-phone-tones.py) | 22050 Hz mono WAV, original 64×64 icon and metadata |
| Signal estimation | [Coverage model](../../tooling/source/phone/valkyrie-asi-suite/valkyrie-phone/tools/signal-coverage/coverage.py) | Repeatable 8×8 loss grid with 59 finite cells and metadata |

Outputs go under ignored `work/demos/`. These run published helper functions via
[the example harness](../../tooling/examples.py), without game inputs. Signal
repeatability is not measured radio accuracy or integrated gameplay validation.
See [setup and portability](../../tooling/README.md) for dependencies and limits.
For every other family, follow [the routing table](../GTA-SA-MOD-WORKFLOW.md#select-and-run-public-tools),
then `list`, `show` and the source's supported runtime recipe.

## Add a scripted interaction

Define the exact GTA SA/CLEO profile and a minimal interaction. Read CLEO AI
and opcode/library references. Check supported opcodes and required runtime,
validate and compile in your script project, then exercise the behavior in the
target game. Return the method, actual outputs, tested scenarios and failures.
Record whether CLEO AI was actually used; do not infer use from a citation.
Consult [valkyrie-pipeline](../VALKYRIE-TOOLING.md#valkyrie-pipeline) for
profile/workflow checks when its expected project structure applies.

## Investigate a native crash

Record executable hash, architecture, crash location and reproduction. Consult
SDK/engine references and bounded binary evidence. Use
[valkyrie-binary](../VALKYRIE-TOOLING.md#valkyrie-binary) for applicable mapping
and signature evidence, then [valkyrie-pipeline](../VALKYRIE-TOOLING.md#valkyrie-pipeline)
for relevant build/package checks in the separate project. Check signatures, calling
conventions and layouts before implementing a focused fix in your plugin repo.
Report compilation, fixture tests and gameplay separately. Publish safe evidence
and reasoning without exporting restricted logs or implementation.

## Change a map or traffic route

For an interior, [survey the host building](INTERIORS.md#survey-before-drawing)
and trace the original doors and mission states before replacing geometry.

Start with the [map editing field guide](MAPPING.md). Pick the symptom,
repeat a measurement on your own scene and keep one review sheet per profile.

Choose authoring references for the exact game/file format. Route world indexes
to [valkyrie-world](../VALKYRIE-TOOLING.md#valkyrie-world), navigation to
[valkyrie-routes](../VALKYRIE-TOOLING.md#valkyrie-routes), and associated assets to
[valkyrie-models](../VALKYRIE-TOOLING.md#valkyrie-models),
[valkyrie-textures](../VALKYRIE-TOOLING.md#valkyrie-textures),
[valkyrie-collision](../VALKYRIE-TOOLING.md#valkyrie-collision) or
[valkyrie-animation](../VALKYRIE-TOOLING.md#valkyrie-animation) as needed. Use an original or
permitted synthetic fixture to document import, edit and export. Check a
deterministic roundtrip and graph/format integrity, then loading and behavior
in the game separately. Return revisions, provenance and observed limits;
do not upload game-derived asset payloads.

### Classic Vice City static world additions

See the [coastline tests](../../research/gta3-native-methods-2026-10-11.md#vice-city-coastline-studies-and-the-limits-of-a-printed-map) for a reversed mall removal, junction alignment, shore joins and outstanding traffic checks.

A December 2026 fixture used GTA Scout revision `0afb8d9` to index the classic
PC IDE and IMG v1/DIR inputs. It indexed 4,418 models and 12,245 texture
occurrences. The loose fonts and menu TXDs produced parser errors. The world
dictionaries used for the test were recovered and verified. Scout's Blender
preview preparer expects IMG v2. A small disposable IMG v2 containing the
selected entries enabled the preview step with the original payloads
byte-for-byte. Inspect multiple azimuths and measure collision before placing
an asset. [GTA Scout](https://github.com/Dryxio/gta-scout/tree/0afb8d9)

For static pieces loaded directly from the DAT, resolve the model IDs and
load IDE, texture dictionary, COL and named atomic DFF before the first IPL.
Place the scene IPL after the zone IPLs. Keep individual loose COL1 records
within the loader's buffer. Recompute the lighting of relocated surfaces
when the input vertices carry shadows from the source site. The fixture
compared the native texture chunk bytes directly. [DAT format](https://www.grandtheftwiki.com/Gta.dat)

The reVC DX9 fixture verified byte-exact DAT restoration on uninstall,
rendered three sites and passed 33 ground queries covering seams,
approaches and clear water. An uninstalled control failed the expected
ground check. Stock executable compatibility and manual vehicle handling
remain unverified. The implementation and game-derived payloads stay
with their respective owners.

When a moved surface looks detached from the stock terrain, compare the
geometry lighting flag, prelight and IPL model render flags before changing
texture pixels. In a reVC DX9 fixture with classic PC data, stock static
world lighting and matching contact-face UV scale and orientation reduced
visible seams in dry midday and night passes. Tests compared the same
camera and weather and kept the placement and collision payloads
byte-identical. [RenderWare stream format](https://thegta.wiki/wiki/renderware-binary-stream-file/)

## Study a multiplayer interface

Choose matching client/server versions and relevant source/documentation.
Compare protocol observations with bounded archived evidence and applicable
[valkyrie-binary mapping tools](../VALKYRIE-TOOLING.md#valkyrie-binary). Reproduce with
synthetic inputs, distinguish byte-level matches from inferred semantics and
record incompatible cases. Keep player/account and operational data excluded.

## Compare graphics or navigation behavior

Read graphics/GPS/radar references and original fork parents. Use
[valkyrie-routes](../VALKYRIE-TOOLING.md#valkyrie-routes) for graph evidence,
[valkyrie-textures](../VALKYRIE-TOOLING.md#valkyrie-textures) for texture audits,
[valkyrie-content](../VALKYRIE-TOOLING.md#valkyrie-content) for original content
methods and [valkyrie-signal](../VALKYRIE-TOOLING.md#valkyrie-signal) for coverage
experiments when those are part of the question. Record game target,
mod combination, configuration and measurement method. Compare only scenarios
actually exercised, including performance or device/reset behavior where
relevant. Publish reproducible observations and dependency limits, not assumed
compatibility across all profiles.

## Analyze development evidence with standalone tools

```powershell
python valkyrie.py demo valkyrie-timing --output work/standalone-demos
python valkyrie.py demo valkyrie-capture --output work/standalone-demos
python valkyrie.py demo valkyrie-diagnostics --output work/standalone-demos
```

The demos create original toy inputs and execute the named commands.
[All nine recipes](../VALKYRIE-DEVELOPMENT-TOOLS.md) declare their contracts,
outputs and untested native behavior. Every new command has a synthetic demo.

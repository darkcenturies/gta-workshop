# From research to a verified improvement

Choose one concrete question and [implementation owner](REPOSITORIES.md).
Consult [Dryxio references](../research/dryxio-catalog.md), original upstreams and
the exact-target [archive](reverse-engineering/README.md). Public research
records evidence; implementation happens in its owner.

## From a reference to a playable result

Start with the [production guide](workshop/PRODUCTION.md) for reference
alignment, photosculpture, asset work, missions, animation, rendering,
visual comparisons and audio. Return unresolved details with the evidence.

For world edits use the [map editing field guide](workshop/MAPPING.md).
Record the winning files and test an unchanged neighbour in every target.

Use one record per proposed change. Start with **game, edition, target day,
reason for the day, evidence date, location or mission, owner and test**.
Tell apart the date of the artwork, its publication and a chosen design
cutoff. Where dates conflict, retain both sources. A reference can establish
one thing while leaving another unknown.

| Step | Lead | Evidence that advances the work |
| --- | --- | --- |
| Identify | Researcher | A dated still, time in a named recording or first-hand account. Mark artistic additions. |
| Compare | Reviewer | Two aligned frames, the actual active selection and one observable difference. |
| Prototype | Artist or designer | One changed variable and an unchanged comparison. Reject a trial if it harms another view. |
| Integrate | Developer | Correct files selected on a fresh start. Neighbouring content and other editions remain intact. |
| Exercise | Tester | A continuous run, a repeat after reload and the failure case. Check the actual distributed version separately. |
| Decide | Lead | Accept, return to a named step with a reason, or defer until a specific reference appears. |
| Return | Maintainer | Keep full proof privately. Publish repeatable findings, negative results, provenance and limits. |

Choose the test that can disprove the proposed fix.

- **People.** Check front, side, head joint, speech, alternate outfits and
  the transition between gameplay and film.
- **Vehicles.** Compare a parked view, a moving pass, a door opening,
  wet and dry light, reflections, damage and distant appearance.
- **Buildings.** Compare silhouette, window count, signs, ground height,
  physical access and the switch to a distant model. Include radar and routes.
- **Story.** Draw each shot with actor, location, prop, cue and the state
  handed to the next shot. Test watch, skip, retry and reload. Keep each
  documented draft separate from authored continuations.
- **Sound and interface.** Record the selected language, listen through a
  scene, check text against speech and test multiple screen shapes.
- **Crashes and performance.** Preserve the trigger. Compare clean and
  modified runs with the same settings. Recheck a proposed fix under the
  original conditions and record unanswered questions.

For worked examples, see the [GTA III and Vice City review](../research/gta3-native-methods-2026-10-11.md#gta-iii-and-vice-city-field-review-14-december-2026)
and [cut-character evidence](../research/gta3-darkel-reconstruction-2026-10-03.md).

## Collect bounded evidence

Record target/version, input SHA-256/size, architecture, image/load base and
VA/RVA for binary addresses. Record source revisions and actual installed
tool/package versions separately. Search indexes before reading large outputs.

Separate observed bytes/behavior from decompiler inference, upstream claims and
hypotheses. Check layout, signatures and calling conventions before applying
native hooks. For authoring work use permitted original/synthetic fixtures in
public reproduction; game-derived payloads remain private/local.

Choose [valkyrie-binary](VALKYRIE-TOOLING.md#valkyrie-binary) for signature,
hook/RPC mapping or bounded export/naming work. Its actual source includes
[signature matching](../tooling/source/workshop/deploy/re-sigmatch.py) and
[Ghidra export](../tooling/source/workshop/deploy/ghidra_scripts/ExportDecompiled.py).
Inspect the entry before choosing the supported host and permitted inputs:

```powershell
python valkyrie.py list --family valkyrie-binary
python valkyrie.py show workshop/deploy/re-sigmatch.py
```

Use the [ten-family routing table](GTA-SA-MOD-WORKFLOW.md#select-and-run-public-tools)
for asset, content, coverage and pipeline questions. Defined analysis/export
tools are public under [tooling/](../tooling/README.md); experimental runtime
implementations remain private.
Follow their owner's recipes. Methods, generated evidence and sanitized results
remain public; a historical source path is not a file available in this tree.

## Implement and validate in the owner

Use the canonical checkout or shared worktree. Preserve unrelated work, run the
relevant existing build and behavioral checks, and report skipped/unknown gates.
Compiler success, test success, package integrity and actual gameplay are distinct.

For generated research compare file hashes/sizes with the published checksum
ledger. Retain original provenance and exact target metadata. Intentional
regeneration needs reviewed changes to metadata and both checksum records.
Do not regenerate archives merely to repair documentation.

## Return the durable outcome

Use [the finding template](../research/finding-template.md). Record the question,
owner, target/revisions, method, evidence, observations/inference, actual checks,
limitations, failed approaches and remaining questions. Include the exact public
tool entry ID, source hash, runtime/package versions, supplied input identity,
command and output when used; distinguish consulted, executed and unsuitable tools.
Commit/push safe findings
through a workshop PR even when implementation stays private.

Preserve full restricted evidence in its private owner. Public return records
explain withholding without exporting code, private history, data or assets.
A failed or unsuitable method is useful evidence; record it accurately.

Review, source merge, binary release and deployment are separate outcomes.

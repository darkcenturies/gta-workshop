# Library coverage, proposals and exclusions

This tracks public knowledge coverage, not private products or a release schedule.
Use [the reference catalog](CATALOG.md), [maps](../GTA-WORKSHOP.md) and
[publication policy](../../PUBLICATION.md).

## Available now

| Material | Location | Evidence limits |
| --- | --- | --- |
| Nineteen approved tools/families | [Method notes](../VALKYRIE-TOOLING.md) | 102 tool/helper source files; three original and nine standalone synthetic demos checked |
| Task-based reference routes | Catalog and colored maps | Applicability is a research route, not tested integration |
| Dryxio GTA inventory and original fork parents | Research reference inventory | Recorded revisions/status; not every reference was installed or reviewed |
| Mod-making, SDK and research methods | Documentation guides | Instructions; actual project recipes and game tests are separate |
| Findings and historical binary/protocol observations | Research notes | Dates, exact targets and inference limits remain explicit |
| Generated archives and approved IDA evidence | Reverse-engineering archive | Exact hashes/provenance; not vendor source or a verified complete rebuild |
| GTA III development methods | [Findings](../../research/gta3-native-methods-2026-10-11.md), [searchable records](../../research/gta3-public-findings.json) | Source review and attributed historical checks; no new game run |

## Proposed additions

| Topic | Useful public contribution | Required evidence |
| --- | --- | --- |
| CLEO scripting | A minimal original tutorial and opcode/profile walkthrough | Recorded tool outputs, compilation and exercised behavior |
| Native plugins | Hook/layout investigation with a permitted synthetic example | Exact target, signature/ABI evidence and executed checks |
| World/model/traffic authoring | Reproducible import/edit/export walkthrough | Permitted fixtures, tool revisions and roundtrip results |
| Multiplayer/server research | Interface explanations and synthetic protocol examples | Exact versions, observed bytes and explicit inference limits |
| Graphics/navigation | Reproducible comparisons and compatibility notes | Configurations, tested scenarios and measured results |

Content-generation and terrain/signal method notes are public. Synthetic examples demonstrate executed helper behavior; they do not establish
measured reception or integrated game behavior.

These are candidates, not completed experiments. Add evidence before changing
their status to completed; useful failed approaches belong in findings too.

## Excluded or withheld

| Material | Why | Public alternative |
| --- | --- | --- |
| Mod/runtime-adapter implementation and mod release packages | Defined tooling is public; mod implementation stays outside the library | Methods, observations and relevant public upstream references |
| Private product inventory and canonical local paths | Repository discovery belongs in the private workspace index | Generic guidance for selecting an implementation project |
| Executable inputs and copied game assets | Redistribution is not approved | Input hashes/provenance and reproduction using separately obtained inputs |
| Credentials, player records and production details | Private/sensitive data | Permitted synthetic evidence and sanitized findings |
| Unsupported claims of complete reconstruction or compatibility | Evidence does not establish them | Exact coverage, actual checks and unresolved questions |

Historical project names may occur in evidence. They do not become product
entries in this library. Every originating task returns safe findings; merge,
release and deployment remain separate statuses.

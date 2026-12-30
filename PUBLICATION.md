# Public references, research and tooling boundary

On 18 December 2026 the owner requested central maintenance of reusable
production methods and tools. The [shared helpers](docs/workshop/TOOLS.md)
extend existing families with 14 modules and four synthetic test modules.
No target assets, game implementation, model weights, voice samples or
private development records are included.

GTA Workshop publishes GTA mod-making guides, upstream references, workflow maps,
findings, approved generated research and **source for the approved Valkyrie tools**. The owner's 2026-10-01 instruction supersedes the earlier
documentation-only restriction specifically for those original ten families and their helpers. On 2026-10-11,
the owner additionally approved nine standalone development tools: scripts,
timing, rendering, population, settings, saves, capture, diagnostics and restoration.
The approved catalogue now has nineteen tools/families; this does not authorize
exporting unrelated source or runtime implementations.

Before assigning or publishing any version, apply
[Kalcor versioning](docs/workshop/PRODUCTION.md#kalcor-versioning).
Resolve missing or conflicting labels, compatibility evidence and upgrade
paths before release. A review of these items grants no distribution rights.

| Material | Boundary |
| --- | --- |
| Defined tool source, helpers, launcher, tests and synthetic examples | Public under `tooling/`, inventoried by `tooling/registry.json` |
| Guides, upstream references, findings and approved generated research | Public with provenance, target metadata and evidence limits |
| New tools outside the nineteen approved scopes | Separate scope review; no bulk export of unrelated scripts |
| Mod implementations, runtime adapters, mod binaries and release packages | Excluded; stay in their implementation destinations |
| Game executables/assets, copied content packs, credentials, player/live data | Excluded; users supply independently permitted inputs |
| Private project ownership, local routing and private Git history | Excluded; stay in the workspace index/private repositories |

Tool source is distinct from the private implementation it may inspect, build
or test. A tool requiring a project tree does not authorize exporting that tree.
Some existing scripts reference historical targets, external host APIs or
project-specific layouts; retain attribution and document prerequisites.
Source publication does not claim compatibility or completed runtime validation.

Preserve original source notices and per-collection licenses. Linking a dependency
does not rebrand or relicense it. Generated research remains third-party-derived
evidence, not original vendor source; the root license does not override its rights.

The earlier owner-authorized knowledge-only history migration remains historical.
This change adds reviewed current tool files without private history or mod code.
Outside downloads/caches cannot be recalled by rewriting history.

The approved public path inventory includes these tool sources; CI checks tool
hashes, Python syntax, defined scope and twelve synthetic examples, plus research
checksums and documentation. Review actual content even when checks pass.
Every task returns committed safe findings. Merge, mod release and deployment
are separate outcomes; publishing tools does not authorize executing deployment.

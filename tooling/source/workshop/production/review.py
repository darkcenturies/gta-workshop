"""Build a Markdown review for any named targets without launching a game."""

import argparse

ROUTES = {
    "references": ("Original file, date, crop, anchors, occlusions, reconstruction limits",
                  "PRODUCTION.md#reference-alignment"),
    "mapping": ("Placement, surface, collision, traffic, LOD, approach and return",
                  "MAPPING.md"),
    "vehicles": ("Palette and material winners, damage, wheels, doors, lights, drive and distant view",
                  "PRODUCTION.md#vehicle-materials"),
    "characters": ("Gameplay, dialogue and cutscene rig, face, neck, costume and contact sheet",
                  "PRODUCTION.md#character-continuity"),
    "photosculpture": ("Camera, fit residuals, unknown depth, withheld view, neutral and speaking poses",
                  "PRODUCTION.md#photosculpture"),
    "missions": ("State trace, failure, retry, skip, resume, reward and second run",
                  "PRODUCTION.md#mission-handoff"),
    "animations": ("Binding, timed contacts, loop seam, camera cuts and return to player",
                  "PRODUCTION.md#animation-contacts"),
    "rendering": ("Pass and material isolation, lighting sweep, excluded controls, HUD and cutscene",
                  "PRODUCTION.md#rendering-controls"),
    "visualizations": ("Matched stills, original pixels, overlays, motion clip and labelled conditions",
                  "PRODUCTION.md#visual-comparisons"),
    "sound": ("Provenance, dry take, processing, final cue alignment, mix, loop and interruption",
                  "PRODUCTION.md#sound-production"),
}


def select(areas=None):
    requested = set(areas or ROUTES) | {"references", "visualizations"}
    if "photosculpture" in requested:
        requested.update(("characters", "animations"))
    unknown = requested - ROUTES.keys()
    if unknown:
        raise ValueError(f"Unknown areas {sorted(unknown)}")
    return [area for area in ROUTES if area in requested]


def report(targets, areas, *, version="main", links=None, checks=()):
    """Targets map edition labels to specific checks. Links are optional per-area Markdown."""
    base = f"https://github.com/darkcenturies/gta-workshop/blob/{version}/docs/workshop/"
    selected = select(areas)
    yield "\n## Review methods\n"
    for area in selected:
        extra = (links or {}).get(area)
        yield f"- [{area}]({base}{ROUTES[area][1]})" + (" / " + extra if extra else "")
    if checks:
        yield "\nOffline checks run once per selection. Native observations remain separate.\n"
        yield ", ".join(dict.fromkeys(checks))
    for label, action in targets.items():
        yield f"\n## {label}\n"
        yield action
        yield "\nRecord winning file and priority, settings, control, route, evidence and open questions."
        yield "\n| Review | Inspect | Result or reason inapplicable | Evidence / next action |"
        yield "| --- | --- | --- | --- |"
        for area in selected:
            yield f"| {area} | {ROUTES[area][0]} | Pending | |"
        yield "\nInstallation, native playback, packaging and rollback require separate observations."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", action="append", required=True)
    parser.add_argument("--area", choices=ROUTES, action="append")
    args = parser.parse_args()
    for line in report(dict.fromkeys(args.target, "Record build and control."), args.area):
        print(line)

#!/usr/bin/env python3
"""discover_areas.py — SAMPLE: find CoWork areas without a dedicated resolver tool.

Bundled with the `filing` skill. ILLUSTRATIVE sample code an LLM adapts (see
`references/ref_drive-discovery.md`). It enumerates candidate drive roots, probes
each for the area marker `cow_area.json`, and prints the registered areas with
their target coverage.

Areas use the CoWork `cow_*` file family (RFC-CONRICA-COWORK-ARTIFACT-RESOLUTION-V1
§3; spec_cowork-area). The area FOLDER name is configurable — this sample defaults
to `Conrica/`, but the authority is the `cow_area.json` marker inside it, never the
folder name.

TWO PATHS — the code walks the MOUNTED-FILESYSTEM path (runs as-is on a mounted
drive); the comments give the RAW-GRAPH equivalent for a session that exposes
Graph:

  1. Enumerate drives
       filesystem: each argv path (a mounted OneDrive / SharePoint library root)
       raw Graph : GET /me/drives ; GET /sites/{id}/drives
  2. Probe each root for the marker
       filesystem: os.path.isfile(root/<area-folder>/cow_area.json)
       raw Graph : GET /drives/{driveId}/root:/Conrica/cow_area.json  (200/404)
  3. Read the cow_* files to learn the conventions (read-by-path is allowed)
       filesystem: read root/<area-folder>/cow_{area,contracts,registry}.json + cow_codex.md
       raw Graph : GET /drives/{driveId}/root:/Conrica/<file>:/content

RULE: no `cow_area.json` -> not an area (a bare `Conrica/` folder is not usable).
The marker sits in the AREA FOLDER at the drive root, never deep in the tree.

USAGE:
  discover_areas.py <drive_root> [<drive_root> ...]
"""
from __future__ import annotations

import json
import os
import sys

# The area folder name is configurable; this sample defaults to `Conrica/`. The
# MARKER file, not the folder name, is what makes a folder an area.
AREA_FOLDER = "Conrica"
MARKER = "cow_area.json"
MARKERS = ("cow_area.json", "cow_contracts.json", "cow_registry.json", "cow_codex.md")


def enumerate_drive_roots(argv_roots: "list[str]") -> "list[str]":
    """Candidate drive roots. Here: the paths passed on the CLI (mounted drives).

    Raw-Graph equivalent — enumerate every reachable drive, then use its root:
        GET /me/drives            # OneDrive Business + connected libraries
        GET /me/followedSites ; GET /sites/{siteId}/drives
    A personal Microsoft account has no SharePoint — only OneDrive. If a
    Sites.Read.All grant is missing, SAY the list is a degraded prefix, do not
    present it as complete.
    """
    return list(argv_roots)


def probe_area(drive_root: str) -> "dict | None":
    """Return the area descriptor if `drive_root/<area-folder>/cow_area.json`
    exists, else None. Read-by-path is fine for discovery (the item-id rule is
    only for cross-drive COPY — see ref_m365-copy)."""
    area = os.path.join(drive_root, AREA_FOLDER)
    if not os.path.isfile(os.path.join(area, MARKER)):
        return None
    desc = {"drive_root": drive_root, "area": area}
    for name in MARKERS:
        p = os.path.join(area, name)
        try:
            with open(p, "r", encoding="utf-8") as fh:
                desc[name] = fh.read()
        except OSError:
            desc[name] = None
    return desc


def target_coverage(area_text: "str | None") -> "list[str]":
    """The targets the area's `cow_area.json` declares — surfaces each target's
    `target_kind` value."""
    if not area_text:
        return []
    doc = json.loads(area_text)
    targets = doc.get("targets") or {}
    return [t.get("target_kind") for t in targets.values() if t.get("target_kind")]


def discover(roots: "list[str]") -> "list[dict]":
    found = []
    for root in enumerate_drive_roots(roots):
        desc = probe_area(root)
        if desc:
            found.append(desc)
    return found


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        sys.stderr.write("usage: discover_areas.py <drive_root> [<drive_root> ...]\n")
        return 2
    areas = discover(argv[1:])
    if not areas:
        print("no CoWork areas found (no drive root carries an <area-folder>/cow_area.json)")
        print("-> if the user wants to file here, run the `enable` step "
              "(scripts/enable_area.py).")
        return 0
    print(f"found {len(areas)} area(s):")
    for a in areas:
        cov = target_coverage(a.get("cow_area.json"))
        has_codex = "yes" if a.get("cow_codex.md") else "MISSING"
        print(f"  - {a['area']}")
        print(f"      cow_codex.md: {has_codex}   targets: {cov or '(none)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

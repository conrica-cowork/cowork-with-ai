#!/usr/bin/env python3
"""enable_area.py — SAMPLE: natively create a CoWork area from scratch.

Bundled with the `filing` skill. This is ILLUSTRATIVE sample code an LLM adapts —
it shows the *shape* of the `enable` step (see the skill body and
`references/ref_enable-area.md`). It is filesystem-based so it runs unchanged on a
mounted OneDrive/SharePoint drive; comments mark where a raw Microsoft Graph call
would substitute.

WHAT IT DOES (order matters — the cow_area.json MARKER is written LAST)
  0. Never-clobber guard: refuse if `<area-folder>/cow_area.json` already exists.
  1. mkdir  <area-folder>/                (default folder name: Conrica/)
  2. write  cow_codex.md                  (human-readable convention)
  3. write  cow_registry.json             (SEED: `conrica.cowork.registry/v1` /
                                           `entries: []`)
  4. write  cow_area.json                 (the MARKER — schema conrica.cowork.area/v1,
                                           domain root + a target per concern) —
                                           written LAST so an abort never leaves an
                                           orphan area marker.

The codex text and the concern->folder targets come from the design-with-the-user
step (the `filing` create method); here they are passed in as plain strings/dicts.

FORMAT AUTHORITY: spec_cowork-area (RFC-CONRICA-COWORK-ARTIFACT-RESOLUTION-V1 §3).
Areas use the frozen `cow_*` file family, as JSON. Registry entries are keyed by
their slug (entry ids are retired); the seed registry is simply `entries: []`.

USAGE (demo run against a scratch dir):
  enable_area.py /path/to/drive_root
  enable_area.py /path/to/drive_root --force-demo   # writes a canned codex/targets
"""
from __future__ import annotations

import json
import os
import sys

# The area folder name is configurable; this sample defaults to `Conrica/`. The
# `cow_area.json` MARKER, not the folder name, is what makes a folder an area.
AREA_FOLDER = "Conrica"

# Seed registry (spec_cowork-area, conrica.cowork.registry/v1). Sparse artifacts
# get registered here later; a fresh area starts empty.
SEED_REGISTRY = json.dumps({"schema": "conrica.cowork.registry/v1", "entries": []}, indent=2) + "\n"


def _area_dir(drive_root: str) -> str:
    return os.path.join(drive_root, AREA_FOLDER)


def area_exists(drive_root: str) -> bool:
    """Never-clobber key: an area IS its `cow_area.json` marker.

    Filesystem probe here. Raw-Graph equivalent (read-by-path is allowed):
        GET /drives/{driveId}/root:/Conrica/cow_area.json   # 200 -> exists
    """
    return os.path.isfile(os.path.join(_area_dir(drive_root), "cow_area.json"))


def render_area(slug: str, concerns: "list[tuple[str, str]]") -> str:
    """Render `cow_area.json` (conrica.cowork.area/v1) from (concern_key, path)
    pairs. Each concern becomes a TARGET rule under the recursive
    `domain root -> path -> target` model: a deterministic folder relative to the
    area's domain root. `context_required: []` because these sample paths are
    static; a real target interpolates `{{account}}` etc. and lists its keys.
    """
    doc = {
        "schema": "conrica.cowork.area/v1",
        "area": {
            "slug": slug,
            "domain_root": {"provider": "m365", "path": "/"},  # sample default; a real area names its store
            "files": {"codex": "cow_codex.md", "registry": "cow_registry.json"},
        },
        "targets": {
            key: {"root": "current-area", "path": path, "target_kind": key, "context_required": []}
            for key, path in concerns
        },
    }
    return json.dumps(doc, indent=2) + "\n"


def _write(path: str, text: str) -> None:
    """Write a text file. On a mounted drive a direct write works; if the host
    blocks direct writes, the three-stage copy workaround applies (see
    references/ref_m365-copy.md). Raw-Graph create-by-path equivalent:
        PUT /drives/{driveId}/root:/Conrica/<name>:/content   (small text files)
    """
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"  wrote {path} ({len(text)} bytes)")


def enable_area(drive_root: str, codex_md: str, concerns: "list[tuple[str, str]]", slug: str = "area") -> str:
    """Create <area-folder>/ + the cow_* files under `drive_root`.

    Returns the area path. Raises FileExistsError on an existing `cow_area.json`
    (never-clobber). Rolls back this run's files on a mid-way failure so an abort
    never leaves an orphan area marker.
    """
    if area_exists(drive_root):
        raise FileExistsError(
            f"{_area_dir(drive_root)}/cow_area.json exists — never-clobber; "
            "defer to the existing area (resolve/sync), do not overwrite."
        )
    area = _area_dir(drive_root)
    written: list[str] = []
    try:
        os.makedirs(area, exist_ok=True)          # 1. mkdir <area-folder>/
        p_codex = os.path.join(area, "cow_codex.md")
        p_registry = os.path.join(area, "cow_registry.json")
        p_area = os.path.join(area, "cow_area.json")
        _write(p_codex, codex_md); written.append(p_codex)                 # 2
        _write(p_registry, SEED_REGISTRY); written.append(p_registry)      # 3
        _write(p_area, render_area(slug, concerns)); written.append(p_area)  # 4 MARKER LAST
    except Exception:
        # Roll back this run so we never leave a half-written area.
        for p in reversed(written):
            try:
                os.remove(p)
            except OSError:
                pass
        raise
    print(f"area ready: {area}")
    return area


_DEMO_CODEX = """# Conrica Area — <name>

Scope: <what this area holds>.

## Struktur
BoK -> BoP -> dir, <=3 Ebenen. Kategorie/Lens, Locator, Breite & Tiefe.

## Filing
- anfrage  -> 10-anfragen
- accounts -> 20-konten

## Naming
<naming policy resolved from the design axes — see filing/ref_naming>.
"""
_DEMO_CONCERNS = [("anfrage", "10-anfragen"), ("accounts", "20-konten")]


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        sys.stderr.write("usage: enable_area.py <drive_root> [--force-demo]\n")
        return 2
    drive_root = argv[1]
    if "--force-demo" not in argv[2:]:
        sys.stderr.write(
            "This is SAMPLE code. Re-run with --force-demo to write a canned\n"
            "codex/targets into <drive_root>/Conrica/, or import enable_area()\n"
            "and pass the codex/targets designed with the user.\n"
        )
        return 1
    try:
        enable_area(drive_root, _DEMO_CODEX, _DEMO_CONCERNS, slug="demo-area")
    except FileExistsError as e:
        sys.stderr.write(f"STOP: {e}\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

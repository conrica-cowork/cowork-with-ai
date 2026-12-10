---
name: ref_drive-discovery
conrica_dev_id: 20260706-142909222-8xk6MYLVVAdFq
purpose: Native M365/Graph discovery of CoWork areas WITHOUT a dedicated resolver
  tool — enumerate drives (OneDrive + SharePoint libraries), search every root for
  the cow_area.json marker, read the cow_* files. Replaces libraries_list / cowork_discover.
locale: en
lifecycle: o1:new
content_digest: sha256:996d8bfa745da1a740299da5dfdf7bad0853f2715f8499d9a522f22f21627b69
---

# REFERENCE — filing / area discovery without a dedicated resolver tool

In serverless mode the MCP discovery tools (`libraries_list`, `cowork_discover`,
`codex_get`) are **not** available. Areas are found purely through the
**native M365/Graph capabilities** Copilot Cowork provides. This reference
describes the serverless discovery path.

## The marker — what makes an area

A registered area is a folder at the **root of a drive** — the folder name is
configurable (default **`Conrica/`**) — carrying the `cow_*` files:

| File | Role |
|---|---|
| `cow_area.json` | **the marker** — makes the location an area; without it, it isn't one. Holds the `domain root → path → target` rules |
| `cow_codex.md` | the codex definition (BoK/BoP/dir, naming, folder logic) |
| `cow_contracts.json` | contract-typed artifact hints (when the area declares any) |
| `cow_registry.json` | concrete sparse artifact instances (may be an empty seed) |

Rule: **no `cow_area.json` → no area.** A bare folder without the marker is not
usable. The marker, not the folder name, is the authority.

## Step 1 — enumerate drives

Collect every reachable drive — the user's OneDrive plus every SharePoint
document library. Via native Graph enumeration:

```
GET /me/drives                       # OneDrive Business + connected libraries
GET /me/followedSites                # followed SharePoint sites
GET /sites?search=*                  # other reachable sites (within scope)
GET /sites/{siteId}/drives           # document libraries per site
```

Record each drive's `id` (driveId) and `name`/`webUrl`. Watch `account_type`: a
**personal** Microsoft account has **no** SharePoint — enumerate OneDrive only,
never imply sites.

**Surface scope limits, don't hide them.** Missing the `Sites.Read.All` grant
(only OneDrive reachable), or enumeration truncated on a large tenant → **tell**
the user the list is degraded/a prefix — never present it as complete.

## Step 2 — look for the area marker at every drive root

Per drive, list the root children and filter for the area folder (default
`Conrica`):

```
GET /drives/{driveId}/root/children                # filter for the area folder, e.g. "Conrica"
```

Then check whether the marker exists (a path-based read is fine for
**reading** — the item-id rule applies to cross-drive **copy**, see
[`ref_m365-copy`](ref_m365-copy.md)):

```
GET /drives/{driveId}/root:/Conrica/cow_area.json           # 200 → area; 404 → no area
```

## Step 3 — read the conventions

For every drive whose area folder carries `cow_area.json`, read the `cow_*`
files:

```
GET /drives/{driveId}/root:/Conrica/cow_area.json:/content
GET /drives/{driveId}/root:/Conrica/cow_codex.md:/content
GET /drives/{driveId}/root:/Conrica/cow_contracts.json:/content   # if present
GET /drives/{driveId}/root:/Conrica/cow_registry.json:/content
```

The area identity + `domain root → path → target` rules come from
`cow_area.json`, the contract-typed artifact hints from `cow_contracts.json`,
the naming/structure convention from `cow_codex.md`, and concrete sparse
instances from `cow_registry.json`. These are the filing rules used in the
`resolve` step — **read, never guessed**.

## Result

A list of usable areas, each: `{driveId, name, cow_area, cow_codex, cow_registry,
cow_contracts?}` — exactly what `cowork_discover` / `libraries_list` / `codex_get`
would have delivered from the MCP.

This discovery flow (enumerate roots → probe each for the `cow_area.json` marker
→ list areas + target coverage) is shown as a runnable, adaptable template in
[`scripts/discover_areas.py`](../scripts/discover_areas.py) — the code walks the
mounted-filesystem path, with comments giving the raw-Graph `GET` equivalent at
each step.

## Alternative surface — the native Cowork tools

If the session doesn't allow raw Graph calls directly, only the abstracted
M365 Copilot tools (`sharepoint_search`, `sharepoint_folder_search`):

- use `sharepoint_folder_search` for the area folder name (e.g. `Conrica`) or the
  file `cow_area.json` across every reachable site/library,
- filter hits to **root level** (the area folder directly at the drive root),
- open the `cow_*` files via the session's file-read capability.

> **Uncertainty (flagged in the report):** which surface Copilot Cowork
> actually exposes — raw Graph `GET` calls vs. only `sharepoint_search` /
> `sharepoint_folder_search` — is environment-dependent. Both paths are
> described here; the running skill uses whatever the session offers. The
> `/me/drives` enumeration assumes file/sites read scope.

## Anti-patterns

- Calling `cowork_discover` / `libraries_list` / `codex_get` — MCP tools, not
  present in serverless mode.
- Treating an area folder **without** `cow_area.json` as an area.
- Counting an area folder deep in the tree (not at the drive root) as an area —
  the marker sits at the root.
- Presenting a degraded/truncated drive list as complete — surface scope
  limits.

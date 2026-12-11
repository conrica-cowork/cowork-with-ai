---
name: ref_enable-area
conrica_dev_id: 20260706-142909222-5GADXta3dCKov
purpose: 'The enable/register method for serverless mode — creating a CoWork area
  from scratch, natively, without a dedicated resolver tool. Design intake (as in
  the Create mode), the cow_* files cow_codex.md/cow_registry.json/cow_area.json in
  a fixed order (the cow_area.json marker last), the verbatim seed cow_registry.json,
  and the never-clobber guard. Format authority: spec_cowork-area.'
locale: en
lifecycle: o1:new
content_digest: sha256:302d5451c056260d4ec65c472990cb4a0b08a129dcd472cebea11bb2a475709b
---

# REFERENCE — filing / creating an area natively (enable / register)

The **primary** registration path when no dedicated Conrica resolver tool is
deployed/authorized at all. A tool-backed connector creates the area marker with
`cowork_area_set` and its contents with `cowork_register`, both behind the STOP gate;
if the connector toolset is absent, it cannot do that
— and then **serverless mode is the only way an area can come into being at
all**. So serverless mode creates the area **natively**: it creates the area
folder (default `Conrica/`) at the drive root and writes the `cow_*` files using
**standard M365/Graph file-write access** — **no** Conrica MCP, **no**
`cowork_area_set` and **no** `cowork_register`.

> **Format authority.** The on-disk formats of a CoWork area are formally fixed
> in `spec_cowork-area`. That spec exists exactly to keep a tool-backed connector
> and the serverless workaround in sync. The area written here **must** match the
> spec exactly, so a resolver recognises it. When in doubt, the spec governs, not
> this reference. The area FOLDER name is configurable; the authority is the
> `cow_area.json` marker inside it, never the folder name.

## When this step runs

After `discover` (detail: [ref_drive-discovery](ref_drive-discovery.md)):

- **A matching area was found** (`cow_area.json` exists) → do **not** create one;
  continue with `resolve`/`sync` into the existing area.
- **No area was found** and the user wants to set one up → **enable**: create
  an area from scratch. This replaces what `oskar-organiser` Create mode +
  `cowork_register` + `cowork_area_set` would otherwise do.

## Never-clobber guard (first, always)

An existing area is **never** overwritten. Before any write:

1. Choose a target drive (OneDrive or a SharePoint library) and confirm it
   with the user.
2. Check whether `cow_area.json` already exists in the area folder at its root
   (path-based `GET …/root:/Conrica/cow_area.json` — reading by path is
   allowed, see [ref_drive-discovery](ref_drive-discovery.md)).
   - **Exists** → **STOP**: this is already a registered area. Create
     nothing, overwrite nothing — defer to it (`resolve`/`sync`).
3. An **area folder without `cow_area.json`** (a half-written/aborted state) →
   do **not** write into it blindly. Report the find to the user and ask before
   writing any of the `cow_*` files — it may be a foreign/partial state that a
   write would damage.

Rule: **an existing area folder or any of its `cow_*` files is never hard
overwritten.** The guard keys on `cow_area.json`.

## Step A — design the codex/targets WITH the user

The convention (what goes where) is **not guessed** — it is designed with the
user, by **the same method as the Create mode**. This mode defines no
convention of its own; it consumes the one `oskar-organiser` designs. The axes in
order (volume → structure → governance/technology/human → naming last):

1. **Volume** first — actors + quantities set the thresholds (locator width,
   breadth/depth). See [ref_design-axes](ref_design-axes.md), part 1.
2. **Structure** per level: category/lens · locator · breadth & depth
   (recursive). See [ref_design-axes](ref_design-axes.md) axis A and
   [ref_classification](ref_classification.md) (BoK → BoP → dir, field →
   domain → discipline, ≤ 3 levels).
3. **Governance · technology · human factors** raised per axis — see
   [ref_design-axes](ref_design-axes.md) axes B/C/D.
4. **Naming last** — resolve the axes into one convention. See
   [ref_naming](ref_naming.md).

The full method and the consolidated `ct_codex-definition` are described in
[ref_create](ref_create.md); the apply step (classify → name → place) in
[ref_apply](ref_apply.md). The design result is the input to the files below.

## Step B — write the files (order: the cow_area.json marker LAST)

The `cow_*` files are written into the freshly created area folder in a **fixed
order** — the **`cow_area.json` marker LAST**. So an abort mid-way **never**
leaves an area marker without its convention (no orphaned marker). If a step
aborts, roll back the files already written in this run and inform the user.

```
0. Native mkdir:  Conrica/            (area folder at the drive root; name configurable)
1. cow_codex.md         — the human-readable convention
2. cow_registry.json    — the SEED registry (empty)
3. cow_area.json        — the MARKER: domain root + a target per concern (LAST)
```

Written natively (the Graph file-write access Cowork provides). For text files
like these a direct write path is fine; if that's blocked on the host, the
same copy workaround applies as when filing documents
([ref_m365-copy](ref_m365-copy.md)).

### 1) `cow_codex.md` — the human-readable convention

The prose codex (BoK → BoP → dir), consolidated from the Step A design: the
area's scope, the three-layer structure, the filing structure (the general
rule + concrete categories/locators), and the naming policy. Free markdown, no
schema requirement — this is the human half. (Format role per `spec_cowork-area`:
the area's "convention" file.)

### 2) `cow_area.json` — the machine-readable convention (the marker)

The `domain root -> path -> target` rules the `resolve` step (and later a
resolver) reads. **Pinned shape** (`spec_cowork-area` §`conrica.cowork.area/v1`):
an `area:` block (identity + `domain_root` + `files`) and a `targets:` map. Each
filing concern becomes a **target rule** — a deterministic folder relative to the
area's domain root:

```json
{
  "schema": "conrica.cowork.area/v1",
  "area": {
    "slug": "<area-slug>",
    "domain_root": { "provider": "m365", "path": "/" },
    "files": { "codex": "cow_codex.md", "registry": "cow_registry.json" }
  },
  "targets": {
    "anfrage": {
      "root": "current-area",
      "path": "10-anfragen",
      "target_kind": "anfrage",
      "context_required": []
    }
  }
}
```

Multiple concerns just add more target rules to the same map. A target's `root`
is `current-area` or the name of another declared target (recursion); `path` is
non-empty, relative to the parent; `context_required` lists the `{{keys}}` the
path interpolates (empty when the path is static). The container shape is fixed
here; what a concern *means* and what `path` it resolves to is this skill's own
design (Step A above) — `spec_cowork-area` does not enumerate concern names or
path values, only the recursive target container both a resolver and this skill
must produce/read identically. Server-side validator + conformance vectors:
`lintArea` / `area_valid` / `area_invalid` in `@conrica/cowork-core`
(`R-COWORK-AREA-*`).

### 3) `cow_registry.json` — the seed registry (verbatim)

An **empty** registry is **valid**, and no id computation exists in this flow
at all — registry entries are keyed by their **slug** (entry ids are retired).
Exactly this content:

```json
{
  "schema": "conrica.cowork.registry/v1",
  "entries": []
}
```

`schema: conrica.cowork.registry/v1` is the versioned type+version marker;
`entries: []` the empty entry list. Nothing else is required for the seed. This
file validates against `conrica.cowork.registry/v1` in `spec_cowork-area`
(`lintCowRegistry`, `R-COWORK-REGISTRY-*`).

## Step C — file normally afterward

Once the area is created, the regular `resolve` → `sync` path runs
([ref_serverless-method](ref_serverless-method.md),
[ref_m365-copy](ref_m365-copy.md)): documents are placed at the
target-resolved paths. **Entering** a sparse artifact into the freshly seeded
registry is a separate, later step — **not** needed when creating the area;
the empty registry is already valid.

If a sparse artifact is indexed later, the entry records its unique **slug**
(the key), the `ct_<slug>@<range>` contract reference(s), the `artifact_role`,
and the `locator` — nothing more. Entries carry **no id** and **no content
fingerprint** of any kind (`spec_cowork-area`,
`R-COWORK-REGISTRY-ID-RETIRED`); the slug is the one and only key.

## Enable — runnable template

The full `enable` flow (never-clobber guard → area folder → `cow_codex.md` →
`cow_registry.json` → `cow_area.json` marker LAST, with roll-back on abort) is
shown as an adaptable, filesystem-based sample in
[`scripts/enable_area.py`](../scripts/enable_area.py) — commented where a
Graph `PUT …/content` replaces the direct write.

## Anti-patterns

- Overwriting an existing area folder or `cow_area.json` — never-clobber, defer
  to the area on a find.
- Writing `cow_area.json` **before** `cow_codex.md`/`cow_registry.json` — the
  marker is **last**, or an aborted run risks an orphaned marker.
- Computing any entry id or content hash — entries are keyed by their slug;
  entry ids and content fingerprints are retired everywhere, MCP path included.
- Inventing a convention instead of designing it with the user by the `oskar-organiser`
  method — targets/naming come from the design, never guessed.
- Attempting `cowork_register` or any Conrica MCP call — the toolset is absent
  in serverless mode; that is exactly why the write is native.
- Creating an area that is **not** spec-valid — a resolver would not recognise
  it; match `spec_cowork-area` exactly.

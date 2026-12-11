---
name: ref_serverless-method
conrica_dev_id: 20260706-142909222-7jB9hYyiTumoH
purpose: The full serverless method — probe (MCP presence) → discover (areas) → resolve
  (target) → sync (copy workaround), including the defer logic when the MCP is present
  and the autonomy doctrine without storage_confirm. Serverless mode is an equal peer
  to the MCP (server) path.
locale: en
lifecycle: o1:new
content_digest: sha256:e8c88b9ab7c4ed38d82ea432d6f6f349940f4f304787dda16c1cae0551ac8bb1
---

# REFERENCE — filing / the serverless method

The detailed flow behind the **Serverless** mode — an equal peer to the MCP
(server) path, not a degraded fallback. The skill body carries the four steps
in short form; this reference is the full method. It runs **autonomously** —
the user has chosen offline filing without a per-write confirmation — but
**carefully**: no blind overwrites, an undefined target is an error.

## Why this mode exists

Serverless mode exists for any session in which the Conrica MCP toolset
(`bootstrap_status`, `storage_write`, `cowork_register`, …) is **not
available** — whatever the cause. The other modes above **stop** in that
state: `bootstrap_status` is absent → STOP. This is exactly where serverless
mode takes over instead of aborting.

The probe is a **general capability check** ("does a connector tool answer?"),
never a diagnosis of one specific failure — the mode applies equally to a host
that simply has no Conrica connector configured, one where it is not
authorized, and one where a connector fault keeps the tools from appearing.

This mode **is** serverless mode — an equal peer to the MCP (server) path,
chosen when the MCP is absent: it replaces the MCP's capabilities with what
the host provides **natively** — standard Microsoft 365/Graph file access —
plus the file-copy workaround.

## Sample code (bundled)

Runnable, dependency-free sample scripts ship alongside this mode — templates
to run/adapt, not a fixed pipeline:

| Script | Role |
|---|---|
| [`scripts/enable_area.py`](../scripts/enable_area.py) | Sample for the `enable` step: never-clobber guard → `<area-folder>/` + `cow_codex.md` → `cow_registry.json` → the `cow_area.json` **marker last** (registry seed `entries: []`). |
| [`scripts/discover_areas.py`](../scripts/discover_areas.py) | Sample for the `discover` step: enumerate drive roots, probe each for the `cow_area.json` marker, list areas + target coverage. Comments cover both the raw-Graph and mounted-filesystem paths. |

## probe — check for the MCP (step 1, always first)

At session start (or whenever a filing action is requested):

1. Check for the Conrica MCP — is `bootstrap_status` (or any of the 13
   connector tools) present in the session's toolset, and does it answer?
2. **Present** → **defer**: this mode does nothing. The MCP is the authority;
   the normal path (`route_filing` → `cowork_register` → `storage_confirm`)
   takes over, including its confirmation gate. Do **not** enter serverless
   mode.
3. **Absent** (no connector tool answers — for any reason) → enter
   **serverless mode**, continue to `discover`.

Serverless mode **never** runs alongside a live MCP — that would be a second,
un-gated write source. This branch is mandatory.

## discover — find usable areas (step 2)

Via native M365/Graph capabilities (detail:
[ref_drive-discovery](ref_drive-discovery.md)):

1. Enumerate reachable drives — OneDrive + every SharePoint document library.
2. At every drive root, look inside the area folder (configurable; default
   **`Conrica/`**) for the marker **`cow_area.json`**.
3. Only drives whose area folder carries `cow_area.json` are usable areas.
4. Per area, read `cow_area.json` + `cow_contracts.json` + `cow_registry.json` +
   `cow_codex.md` — these are the filing conventions (naming, target paths,
   `domain root → path → target`).

No area found → tell the user: no registered filing system on the reachable
drives. With the Conrica MCP absent, serverless mode is the **active**
path and **can create an area natively** — if the user wants to set one up,
continue to the `enable` branch (detail:
[ref_enable-area](ref_enable-area.md)): design the codex/targets with the
user (the Create mode's method), then write the area's `cow_*` files natively
(the `cow_area.json` marker last). **Never-clobber:** an existing area
(`cow_area.json` present) is never overwritten.

## resolve — determine the target (step 3)

For the entry:

1. **Classify** — which concern (e.g. `anfrage`, `accounts`)?
2. **Resolve the target** — walk the matching area's `cow_area.json`
   `domain root → path → target` rules (with `cow_contracts.json` hints) to the
   target folder.
3. **Naming** — the filename per the codex convention (e.g. a pattern like
   `YYnn.short-label`), read from `cow_codex.md`.
4. Multiple areas match → ask the user which. No concern match →
   **error**, ask the user. Never place at a guessed location.

The convention semantics are `oskar-organiser`'s own (BoK → BoP → dir; area, codex,
contract) — this mode **consumes** its `ct_codex-definition`; it defines no
convention of its own.

## sync — file via the copy workaround (step 4)

Detail: [ref_m365-copy](ref_m365-copy.md).

1. Write the file to `/mnt/workspace/output/<file>`.
2. Cowork mirrors it live into the OneDrive session folder.
3. Graph cross-drive copy (item-id based) into the area's resolved SharePoint
   target folder.
4. Verify: the target item appears, `size > 0`.

**Conflict handling.** If a same-named file already exists at the target:
- It belongs to this entry (an update) → update pattern: clear the old version
  (trash/rename), then copy — never overwrite hard.
- It's a foreign file → do **not** overwrite; `conflictBehavior: rename` or ask
  the user.

## Autonomy doctrine

The user has chosen **fully autonomous** offline filing. So there is **no**
`storage_write` → `storage_confirm` gate per write (that was the MCP model).
Instead:

- No prompt per file; the four steps run through.
- **But:** no blind overwrites (conflict handling above), an undefined target
  is an error, and every write is verified.
- After filing, an inline **sync log** to the user: a table of file /
  direction / action / status — transparency replaces the gate.

## Compass — between steps

On entering the mode and between steps, emit the readout inline; axis labels
stay German in every locale:

- **Ziel** (goal) — e.g. *file this entry into the right `Conrica/` area,
  without the Conrica MCP*.
- **Stand** (status) — which steps are done (e.g. *MCP absence confirmed, 1
  area found; open: target resolve, sync*).
- **Nächster Schritt** (next step) — the next single action and its input.

## Anti-patterns

- Calling a Conrica MCP tool in serverless mode — their absence is exactly the
  trigger.
- Computing registry-entry ids or content fingerprints — entries are keyed by
  their **slug** (entry ids are retired, `R-COWORK-REGISTRY-ID-RETIRED`);
  content fingerprints are retired everywhere, the MCP path included.
- Entering serverless mode while the MCP is present — the MCP has priority.
- Overwriting an **existing** area (`cow_area.json` present) —
  never-clobber, defer to it instead (creating a *new* area when none exists is
  allowed: [ref_enable-area](ref_enable-area.md)).
- Overwriting blindly, or placing at a guessed location — conflict handling /
  error instead.

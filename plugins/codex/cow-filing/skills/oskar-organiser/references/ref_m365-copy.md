---
name: ref_m365-copy
conrica_dev_id: 20260706-142909222-C2tr4qhxqU3JR
purpose: The file-copy workaround for autonomous serverless filing — three-stage sync
  (/mnt/workspace → OneDrive mirror → SharePoint via Graph POST /copy, item-id based),
  session UUID from .session-metadata.json, the update pattern (clear rather than
  overwrite), WITHOUT the storage_confirm gate.
locale: en
lifecycle: o1:new
content_digest: sha256:951a0a53025504eb0090df836b47f399aba2624f8dafda79030221f5fb5af33d
---

# REFERENCE — filing / the file-copy workaround

The mechanical write path of serverless mode. It is the same three-stage sync
used by the MCP-backed transport layer, but **without** the `storage_write` →
`storage_confirm` gate: the user has chosen fully autonomous filing. The
**caution invariants** (no blind overwrites, verification) remain.

## Why not a direct upload

On Copilot Cowork, a direct `PUT /content` is blocked (JSON wrapping corrupts
the content). Hence the detour: **session workspace → OneDrive mirror →
SharePoint cross-drive copy**.

## Three-stage sync

```
/mnt/workspace/output/<file>
  ↓  (the Cowork platform mirrors live)
the user's OneDrive Business (/Documents/Cowork/sessions/<UUID>/workspace/output/<file>)
  ↓  (Graph POST /copy, item-id based)
the SharePoint target library — the Conrica/ area folder
```

1. The mode writes to `/mnt/workspace/output/<file>` (Cowork-internal, fast).
2. Cowork mirrors it live into the OneDrive session folder. **No wait** — the
   file is immediately available as a OneDrive item.
3. The mode triggers a Graph cross-drive copy from OneDrive to the SharePoint
   target.

## Session-id resolution

**Source of truth:** `/mnt/workspace/.session-metadata.json`.

```
1. Read /mnt/workspace/.session-metadata.json
2. JSON-decode the `output_files` field
3. Extract the session UUID from the first `ip` value:
   "Cowork/sessions/<UUID>/workspace/..."  →  <UUID>
4. IF an entry carries `did` (driveId) and `iid` (itemId) → use them directly,
   no extra Graph call needed
```

If `.session-metadata.json` is missing, fall back to a Graph search:

```
GET /me/drive
GET /me/drive/root:/Documents/Cowork/sessions:/children
   ?$orderby=lastModifiedDateTime desc&$top=1
```

The search fallback is unreliable under parallel sessions.

## Cross-drive copy

```
POST /drives/{oneDriveId}/items/{sourceItemId}/copy
Body: {
  "parentReference": {"driveId": "{sharePointDriveId}", "id": "{targetFolderId}"},
  "name": "{targetName}"
}
```

Response: `202 Accepted`, empty body. The copy runs async.
`{sharePointDriveId}` and `{targetFolderId}` come from area discovery + target
resolve.

## Verification (mandatory — replaces the gate)

```
GET /drives/{sharePointDriveId}/items/{targetFolderId}/children
```

The file must appear, `size > 0`. On `size: 0`, wait briefly and check again.
Because this is autonomous (no `storage_confirm`), verification is the only
safeguard that the write arrived — **never skip it**.

## Conflict handling & update pattern

Caution despite autonomy (hard rule 5 of the mode body):

- **A foreign same-named file at the target** → do **not** overwrite.
  `conflictBehavior: rename` or ask the user. Never blindly replace a foreign
  item.
- **Updating your own file** (a new version of an already-filed entry):
  1. Write the updated version to `/mnt/workspace/output/<file>`.
  2. Determine the source item id in the OneDrive mirror.
  3. **Clear the target file** — move the old version to `zz-cowork-trash/` on
     the target drive via a same-drive MOVE (never a hard overwrite; version
     history stays).
  4. Run the cross-drive copy.
  5. Verify.

Never a direct `PUT /content` with a JSON body — it corrupts the content.
Emergency recovery via `POST /versions/{n}/restoreVersion`.

## Constraints

- **Path-based blocked (copy):** `root:/path:/copy` fails in the MCP/Cowork
  wrapper. Cross-drive copy is always **item-id based**. (Reading by path —
  `root:/Conrica/...:/content` — is allowed; see [`ref_drive-discovery`](ref_drive-discovery.md).)
- **`conflictBehavior: replace` on cross-drive does NOT work.** Clear the
  target first, or use an `--OLD-YYMMDD-HHMM` rename.
- **Cross-drive MOVE (PATCH parentReference between drives):** rejected by
  Graph with a 400. Always COPY + source-to-trash.

## Anti-patterns

- **Direct upload from workspace into SharePoint.** Doesn't exist — always via
  OneDrive mirror + cross-drive copy.
- **Hardcoding the session id.** Read it from `.session-metadata.json`.
- **A path-based copy call.** `root:/path:/copy` fails.
- **`conflictBehavior: replace` on cross-drive.** Doesn't work.
- **Attempting a cross-drive MOVE.** 400 error.
- **Skipping verification because it's autonomous.** That's exactly when it's
  mandatory.
- **Overwriting a foreign file.** Clear it / rename / ask first.

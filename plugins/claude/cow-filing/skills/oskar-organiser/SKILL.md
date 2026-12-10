---
name: oskar-organiser
description: Oskar Organiser (Oskar Ordner), the filing agent — design a codex (knowledge
  base) and file entries into it. Create lays a codex out and registers it via the
  service; apply assesses an existing codex and guides the intake; bootstrap is the
  safe first-time entry (detect → explain → pause); serverless is the MCP-absent peer
  — native M365/Graph file access + the copy workaround, chosen by a deterministic
  capability probe, not a symptom. Org-agnostic; an organisation's binding conventions
  live in its own dir layer.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: en
  id: GxkCsiqJbQWv2dquEBhCSS
  content_digest: sha256:e88bbd2ebf5c3bbef3fa556ff361cbb1e12502a43630dda7132baa067017ba85
---

# Oskar Organiser — filing

**Designs and applies a filing system** — a *codex*, the knowledge base of an
organisation or a person. A codex is layered **BoK → BoP → dir** (Body of
Knowledge → Body of Practice → Directive; detail + UDC scheme:
[ref_classification](references/ref_classification.md)) and laid out on a small
set of design axes (structure, governance, technology, human factors) that
resolve into one naming convention.

**Out-of-Scope:** one organisation's *binding* conventions (its concrete numbers,
folder names, rules) — that is its own **dir** layer, authored separately.
Operational multi-user filing is the solo/team tier.

## Modes

- **Bootstrap** (`#filing-bootstrap`) — the first-time entry: detect → explain →
  hand pacing to the user, **before** any design question. It is what the bundled
  `route_filing` router invites into when a drive is greenfield.
- **Create** (`#filing-create`) — design a codex; consolidate the axes into a
  `ct_codex-definition` the service registers into the share.
- **Apply** (`#filing-apply`) — assess an existing codex, then guide the intake:
  classify, name, place.
- **Serverless** (`#filing-serverless`) — the MCP-absent peer: native
  Microsoft-365/Graph file access + the copy workaround, chosen by a
  deterministic `bootstrap_status` probe (never a symptom string) — including
  creating a `Conrica/` area from scratch when none exists. An equal peer to
  the modes above, not a degraded fallback; its own hard rules and autonomy
  model are below.

## Hard rules (server modes: create, apply, bootstrap)

The MCP-backed modes above share these; **Serverless** operates under a
different autonomy model (no service delegation, no confirmation gate) — its
own hard rules are in its own section below.

1. **Naming LAST.** Never solicit naming — a bucket/phase scheme, prefixes, a
   filename pattern such as `YYnn.kurz-bezeichnung`, a `FAKTEN.md` convention —
   for a level before that level's structure axis (lens · locator ·
   breadth/depth) is settled. If the user jumps ahead, decline and return to the
   open structure axis first. Proven by the `test_naming-last` behavioural
   check (repo test tier, not shipped).
2. **Delegate infrastructure to the service.** `storage_write`/`storage_move`
   are for **content only**; the area, codex, and registry
   (`cow_area.json`, `cow_codex.md`, `cow_registry.json`) are
   written by **`cowork_register`** (materialise) — never hand-written, never
   `storage_move`d into place. Read the codex back with `codex_get` (the share is
   authoritative). Full contrast + checklist:
   [ref_delegation](references/ref_delegation.md).
3. **STOP-gate.** App-side writes (`contracts_put`) touch no drive; drive writes
   (`cowork_register` → `storage_confirm`) are gated — nothing reaches a drive
   without an explicit `storage_confirm`, and the skill says so before proposing.
4. **No file moves or renames** in bootstrap/registration — convention +
   registration only; legacy migration is a separate concern.
5. **One decision at a time**; the compass readout between steps — **Ziel ·
   Stand · Nächster Schritt** (what we're after; axes decided/open; the next
   single decision and its input). Format it inline; do not depend on an
   external conrica base reference.

## Create — design a filing system

A **process** mode: guide the user through every axis, one decision at a time —
never choose silently. Ask the sub-mode at entry: `design` (walk the axes →
`ct_codex-definition`, registered into the share by the service) or `audit`
(reconcile definition vs tree → `ct_codex-audit-report`; proposes deltas, never
moves files). The order is fixed: **volume (Mengengerüst) → structure per level
(lens · locator · breadth/depth) → governance/technology/human factors → naming
LAST → consolidate → gated registration** via `cowork_register` (hard rules 1–3).

Full method, the consolidated definition's four parts, and the audit flow:
[ref_create](references/ref_create.md). Axes:
[ref_design-axes](references/ref_design-axes.md) ·
[ref_locator-principle](references/ref_locator-principle.md) ·
[ref_naming](references/ref_naming.md) · report layout:
[ref_audit-report](references/ref_audit-report.md).

## filing-apply {#filing-apply}

### Apply — file an entry

Files an entry against an **existing** codex — it never redesigns. First
**assess**: read the codex from the share via `codex_get` (or, with no area,
recover the convention from the directory tree); where tree and definition
disagree, surface it — do not guess. Then the intake: **classify → name →
place**, emitting a `ct_filing-placement`. An **undefined target is an error**,
never a guess; content is written with `storage_write`, a registered artifact
goes through `cowork_register` (hard rule 2).

Full method: [ref_apply](references/ref_apply.md).

## filing-bootstrap {#filing-bootstrap}

### Bootstrap — first-time entry

The safe first-time front — it works cleanly, not fast:

1. **Detect (always first).** Call `bootstrap_status`. `greenfield` → state the
   verdict in **≤3 sentences**, then explain. `partial`/`configured` → a short
   "where we are" readout; `configured` reads the codex from the share
   (`codex_get`) and routes into apply. A `connection_invalidated` error means
   reconnect — not greenfield.
2. **Explain (greenfield, before any design question).** Orient on **codex**
   (BoK/BoP/dir), **area** (a folder carrying the `cow_area.json` marker),
   and **targets** (`domain root → path → target`, e.g. `anfrage`, `accounts`) — then
   **STOP and hand pacing to the user**. No axis question may precede this pause.
3. **Scope dialog.** Enumerate libraries with `libraries_list`; confirm each
   in/out/legacy, one at a time. Branch on `account_type` (`personal` → OneDrive
   only, no sites); surface `insufficient_scope` and `truncated` rather than
   hiding them. User corrections are authoritative.
4. **Guide.** Walk the create-mode design under the hard rules (naming LAST, one
   decision at a time, compass readout between steps), then register via the
   service (hard rules 2–3).

Full entry protocol: [ref_bootstrap](references/ref_bootstrap.md).

### Serverless — file without the MCP

Filing has **two equal modes**, chosen by availability, not primary-vs-fallback:
**server mode** (the Conrica Cowork MCP connector — `bootstrap_status`,
`storage_write`, `cowork_register`, `codex_get`, …) and **serverless mode**
(native Microsoft-365/Graph file access, when the MCP is absent). The modes
above **stop** when `bootstrap_status` doesn't respond; serverless is what runs
instead of stopping.

**The trigger is a deterministic capability probe, not a symptom.** Probe
`bootstrap_status` (or any of the 13 connector tools) — it answers → the MCP is
present, this mode does nothing, the normal path takes over (hard rules 2–3
above apply). No tool answers → serverless mode is entered, regardless of *why*
(not deployed, not authorized, not injected, connection invalidated).

**In scope — enabling an area from scratch.** If the MCP is not deployed/
authorized at all, serverless mode is the *only* way an area can come into
being: it may create the area folder + write the `cow_*` files
(`cow_codex.md`/`cow_registry.json`/`cow_area.json`) natively (never via
`cowork_register`). The codex/targets **design** still runs by the Create mode's
method (volume → structure → governance/technology/human → naming last) — this
mode invents no convention of its own. **Never-clobber:** an existing area
(`cow_area.json` present) is never overwritten — defer to it instead of creating
a new one.

#### Hard rules (serverless mode)

1. **The probe decides, not the symptom.** As above — never key off any
   connector error text; key off whether a connector tool actually answers.
2. **Native discovery only.** `libraries_list`, `cowork_discover`, `codex_get`
   are unavailable in serverless mode — drives and areas are found purely
   through Cowork's native M365/Graph capabilities. Detail:
   [ref_drive-discovery](references/ref_drive-discovery.md).
3. **Register natively when there's no MCP and no area — never clobber.** A
   drive whose area folder carries `cow_area.json` is a usable area; its
   conventions come from `cow_area.json` + `cow_codex.md` — read,
   never guessed. No area found and the user wants one → create the area folder +
   the `cow_*` files directly (the `cow_area.json` marker last), no
   `cowork_register`. An existing area is never overwritten — defer to it. Method:
   [ref_enable-area](references/ref_enable-area.md).
4. **Copy workaround, never a direct upload.** Write to the session workspace,
   then a three-stage sync (`/mnt/workspace/output/<file>` → the mirrored
   OneDrive session folder → the SharePoint target library via Graph `POST
   /copy`, item-id based). Never `PUT /content` directly — it corrupts
   content. Detail: [ref_m365-copy](references/ref_m365-copy.md).
5. **Autonomous, but careful.** No per-write confirmation (unlike the
   `storage_write` → `storage_confirm` gate above). Still: set
   `conflictBehavior` deliberately, never blindly overwrite a foreign file —
   clear it first (trash/rename) if a same-named target exists.
6. **An undefined target is an error**, never a guess — same as the server
   modes above.

## filing-serverless {#filing-serverless}

A **process** mode — core flow `probe → discover → resolve → sync`; **enable**
is the branch after `discover` when no area exists and the user wants to set
one up. Compass readout between steps as in the other modes.

Full method (probe → discover → enable → resolve → sync, sample scripts,
anti-patterns): [ref_serverless-method](references/ref_serverless-method.md).

## CoWork artifact resolution (full profile)

Use this profile only for contract-typed artifacts declared by this skill. Do not run artifact discovery for ordinary inline text or ad hoc files.

### Artifact resolution: tool routing

Use this block when the host may expose a dedicated CoWork artifact-resolution
tool.

```yaml
content_type: router
name: artifact-tool-routing
skill_type: process
trigger: ["resolver tool may be available", "find CoWork artifacts"]
steps: [ask-tools, prefer, fallback, verify]
```

#### Method

1. Search or inspect available tools with this capability question:
   `find Conrica CoWork artifacts for a contract-typed input or output`.
2. Prefer a dedicated resolver tool such as `cow_find_artifacts`,
   `cow_resolve_artifact`, or `cow_discover_areas` when available.
3. Treat generic search as candidate discovery only, not as the resolver.
4. If no dedicated tool is available, run the same tool-independent protocol with
   bundled files and ordinary read/list/search capabilities.
5. If neither a resolver tool nor the ordinary file/search capability required
   for the task is available, tell the user what capability is missing and that
   they may need to connect the appropriate runtime-specific tool or connector.
   Use exposed runtime names where available; do not invent connector names.
6. Verify returned candidates in the consuming skill before use.

See [tool-independent algorithm](references/ref_cow-artifact-tool-independent-algorithm.md).

### Artifact resolution: bundled hints first

Use this block when the current skill declares contract-typed inputs or outputs
and ships artifact resolver hints, cached locators, or packaged snapshots.

```yaml
content_type: router
name: artifact-hints
skill_type: process
trigger: ["an artifact for a declared contract is needed", "bundled hints are present"]
steps: [load, classify, verify, continue]
```

#### Method

1. Load bundled hint files and packaged snapshots carried by the current skill,
   prompt, app, or area.
2. Classify each bundled item as a locator hint, area hint, preferred instance,
   or packaged artifact snapshot.
3. Never treat a hint as authority. Verify any live candidate before use.
4. Use a packaged snapshot only when the consuming skill explicitly allows it
   and no better live artifact is available.

See [resolution profiles](references/ref_cow-artifact-resolution-profiles.md) and
[bundling rules](references/ref_cow-artifact-bundling.md) for profile and precedence
rules.

### Artifact resolution: discovery

Use this block when hints do not resolve an artifact for a contract or when the
task requires live storage state.

```yaml
content_type: router
name: artifact-discovery
skill_type: process
trigger: ["no verified hint candidate", "discover CoWork artifacts", "find artifact for contract"]
steps: [bound, discover, descend, collect]
```

#### Method

1. Bound discovery by explicit user context, current folder, selected file/URL,
   known workspace, or bundled area hint.
2. Look for CoWork area files at bounded roots.
3. Apply `domain root -> path -> target` recursively until the target context is
   specific enough for the requested contract type.
4. For sparse contract types, read registry entries. For dense contextual
   contract types, test local naming rules inside the resolved target.
5. Pass every candidate to verification before use.

See [tool-independent algorithm](references/ref_cow-artifact-tool-independent-algorithm.md)
and [area model](references/ref_cow-artifact-area-model.md).

### Artifact resolution: verify candidate

Use this block before a candidate file, provider item, sidecar, or packaged
snapshot is consumed as an artifact for a contract.

```yaml
content_type: router
name: artifact-verify
skill_type: process
trigger: ["candidate artifact found", "before using artifact for contract"]
steps: [existence, marker, context, freshness, decision]
```

#### Method

1. Confirm the candidate exists and is readable in the acting user's context.
2. Check artifact metadata: frontmatter, sidecar, provider metadata, or bundled
   snapshot marker.
3. Confirm the artifact declares or otherwise matches the expected contract type.
4. Confirm context keys match the task, such as brand, account, project, or area.
5. If ambiguity remains, ask the user to choose. Do not guess.

See [artifact verification](references/ref_cow-artifact-verification.md).

### Artifact resolution: write artifact

Use this block when the current skill produces an artifact that satisfies a
contract and should persist in user-owned or Conrica-owned storage.

```yaml
content_type: router
name: artifact-write
skill_type: process
trigger: ["produce artifact for contract", "persist resolved output", "register artifact"]
steps: [resolve-target, place, describe, write, register]
```

#### Method

1. Resolve the target context before writing. Placement follows the area model,
   not a private filename convention.
2. Write the artifact with frontmatter when the format supports it.
3. For binary or provider-native formats, write a sidecar metadata artifact.
4. Register sparse artifacts or exceptional contextual artifacts according to
   local area rules. Do not register every dense project-local file by default.
5. Preserve provider permissions and never bypass required write gates.

See [area model](references/ref_cow-artifact-area-model.md) and
[artifact verification](references/ref_cow-artifact-verification.md).

### Artifact resolution: storage adapter

Use this block when a contract-typed artifact must be read from, written to, or
moved inside a runtime-specific storage system.

```yaml
content_type: router
name: artifact-storage-adapter
skill_type: process
trigger: ["storage-specific instruction needed", "SharePoint write workaround", "Google Drive hint"]
steps: [identify-runtime, select-adapter, apply, verify]
```

#### Method

1. Identify the active runtime and storage backend from available tools,
   connected apps, selected files, URLs, or bundled hints.
2. Select the narrowest applicable storage instruction block.
3. Apply storage-specific constraints before writing or moving files.
4. Verify the resulting artifact through the artifact codex.

Copilot Microsoft 365 SharePoint may require a copy-based write workaround
instead of direct file upload. Other runtimes may need their own bundled
instructions, such as Google Drive locator hints or provider-native sidecar
rules.

See [storage adapters](references/ref_cow-artifact-storage-adapters.md).

---
name: ref_create
conrica_dev_id: 20260702-165252743-7s6VurtLJT8qn
purpose: The create-mode detail — the guided intake of the design axes (volume → structure
  → governance/technology/human → naming last), the audit reconciliation flow, and
  the consolidated ct_codex-definition the service persists into the share.
locale: en
lifecycle: o1:new
content_digest: sha256:d0eac2d13ef5de8bd7a7ce57d3f038a8e8b0b50a530ee0f1f2162b6d35369f57
---

# REFERENCE — filing / the create-mode method

The full method behind `#filing-create`. The L1 carries the mode table and the
hard rules; this reference is the per-step detail.

## Modi — ask at the entry

**Never route implicitly.** Two modes:

| Mode | Owner (in the share) | Purpose |
|---|---|---|
| `design` | `cow_codex.md` + `cow_area.json` (written by the service) | walk the axes, consolidate intake → `ct_codex-definition`, register via `cowork_register`, then set the marker via `cowork_area_set` |
| `audit` | `cow_codex-audit_<YYYYMMDD>.md` | reconcile the definition against the tree → `ct_codex-audit-report` |

## `design` — guided intake of the axes

Walk the user through **all** axes, one decision at a time; estimate the volume
first because it sets the thresholds.

1. **Volume (Mengengerüst)** — ask for actors and counts *before* designing; they
   set the thresholds for locator width and breadth/depth.
2. **Structure** — for each level, ask the **category/lens** (function ·
   knowledge/UDC · value-stream · process · stakeholder), the **locator**, and
   the **breadth & depth** shape. Recursive: every target folder runs it again.
   See [ref_design-axes](ref_design-axes.md),
   [ref_locator-principle](ref_locator-principle.md).
3. **Governance · technology · human factors** — surface each axis; their binding
   detail is a dir / solo / team concern, not the free codex tier. See
   [ref_design-axes](ref_design-axes.md).
4. **Naming** — resolve the axes into one convention, **last**, not up front. See
   [ref_naming](ref_naming.md).
5. **Consolidate & register** — merge the answers into one `ct_codex-definition`
   and **hand it to the service** to persist: the connector writes the codex into
   the area — `cow_codex.md` (human) + `cow_contracts.json` (machine) — via
   `cowork_register` (which materialises), and then the marker `cow_area.json` via
   `cowork_area_set` — the marker LAST, both behind the STOP-gate. The skill never
   hand-writes area files ([ref_delegation](ref_delegation.md)).

The consolidated definition has four parts:

- **Axis answers** — the answers to the questions on **all** axes (volume,
  structure, governance, technology, human factors), dated.
- **Codex** — the codex definition: its scope and the three-layer layout
  (BoK / BoP / dir).
- **Filing structure** — **general** (the overarching rule: lens + locator +
  breadth/depth per level) **+ specific** (the concrete categories and locator
  values for this codex).
- **Naming policy** — **general** (the overarching naming rule resolved from the
  axes) **+ specific** (the concrete naming patterns per area / kind).

This is the record the apply mode reads back (via `codex_get`) — the design is
not left tacit, and it lives **in the share**, not app-side.

## `audit` — regular reconciliation → report

Run **regularly** (e.g. on a cadence, or before a big intake). Read the stored
`ct_codex-definition` and the codex's **actual directory tree**, reconcile the
two, and **write a report** — `CODEX_AUDIT_<YYYYMMDD>.md`, a `ct_codex-audit-report`.

1. **Reconcile** — definition vs tree, per level: volume estimated vs actual, lens
   and locator defined vs observed, naming conformance.
2. **Findings** — record each drift as a finding with a **severity**
   (blocker / warn / info) mapped to a named [anti-pattern](ref_design-axes.md).
3. **Propose deltas** — recommend corrective changes to the definition as
   **proposals**; the audit never moves files or rewrites the definition.

The report's literal layout is in [ref_audit-report](ref_audit-report.md).

## Output

| Mode | Stored decision | Contract |
|---|---|---|
| `design` | `cow_codex.md` (via `cowork_register`) + `cow_area.json` (via `cowork_area_set`) in the share | `ct_codex-definition` |
| `audit` | `cow_codex-audit_<YYYYMMDD>.md` | `ct_codex-audit-report` |

## Anti-Patterns

A `misc/` catch-all (a missing category); org-hierarchy as the backbone (breaks
on every reorg); a locator type that changes mid-level (unsortable); deep nesting
"because it's logical" (path-length break). Detail in
[ref_design-axes](ref_design-axes.md) and
[ref_locator-principle](ref_locator-principle.md).

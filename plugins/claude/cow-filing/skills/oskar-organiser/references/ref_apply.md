---
name: ref_apply
conrica_dev_id: 20260702-165252743-9BTFqxjc2AHke
purpose: 'The apply-mode detail — assess the codex as it stands (read the convention
  from the share via codex_get, or recover it from the tree), then the guided intake:
  classify, name, place — hard-failing on an undefined target.'
locale: en
lifecycle: o1:new
content_digest: sha256:90b8d487e4826469f1e67dc59af42fb4eb6d0c1daf2b44db8c151c7d14e32e41
---

# REFERENCE — filing / the apply-mode method

The full method behind `#filing-apply`. The L1 carries the mode table and the
hard rules; this reference is the per-step detail.

## Assess the current structure

Before filing, recover the codex's convention. **Read the codex from the share
with `codex_get`** (`cow_codex.md` + `cow_area.json`, cache-backed —
the binding convention is *in the share*, not app-side state); otherwise, when no
area is registered, **read the codex as it stands** — a directory tree or file
listing (`tree`, `find`, `git ls-files`, or a pasted folder view) — and recover
the convention **in force** from it:

- the **lens** at each level (function · knowledge/UDC · value-stream · process ·
  stakeholder) — [ref_design-axes](ref_design-axes.md);
- the **locator** at each level — the numbering/sorting scheme actually used —
  [ref_locator-principle](ref_locator-principle.md);
- the **naming convention** the existing entries follow —
  [ref_naming](ref_naming.md);
- the **breadth & depth** shape, and which levels are classification vs. where the
  instances (the mass) live — [ref_classification](ref_classification.md).

Reconcile against an explicit definition when one exists; where the tree and the
definition disagree, or a target is undefined or ambiguous, **surface it** — do
not guess. This assessment is what **guides the intake** below: every step files
*into the structure that is actually there*.

## Method (guided intake)

File the entry against the assessed structure.

1. **Classify** — assign **Field → Domain → Discipline** (≤ 3 named levels;
   discipline = `<work>:<ka-slug>`) using the lens recovered above. See
   [ref_classification](ref_classification.md). Surface cross-field cases, never
   auto-resolve them.
2. **Name** — apply the codex's naming convention to the entry. See
   [ref_naming](ref_naming.md).
3. **Place** — resolve the target folder via the locator scheme read off the
   tree. See [ref_locator-principle](ref_locator-principle.md). An **undefined
   target is an error** — never invent or guess a folder; if the right home does
   not yet exist, say so (that is a create-mode change), don't improvise one.
   Writing the entry's **content** is `storage_write` (behind `storage_confirm`);
   if the entry is a **registered artifact** fulfilling a contract, place +
   register it through `cowork_register` (the service, which also updates
   `cow_registry.json`) — never hand-write the registry
   ([ref_delegation](ref_delegation.md)).

## Output

| Decision | Contract |
|---|---|
| Classification + resolved name + target path (or a hard error) for the entry | `ct_filing-placement` |

## Anti-Patterns

Inventing a folder instead of failing; auto-resolving a cross-field entry;
improvising a name outside the convention; a fourth classification level. Detail
in [ref_classification](ref_classification.md) and [ref_naming](ref_naming.md).

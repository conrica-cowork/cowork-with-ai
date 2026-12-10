---
name: ref_audit-report
description: The literal layout of the codex audit report (CODEX_AUDIT_<YYYYMMDD>.md)
  that filing-create emits — section skeleton, severity scale, and how findings map
  to the filing anti-patterns.
locale: en
conrica_dev_id: 20260623-122320917-CRxMM1dtMkekx
content_digest: sha256:8d4e28351b7cc07bd3f44ba1bbed5e33555c40aa6b6e668659941cf7790ea449
---

# The codex audit report

The report `filing-create` writes when it audits a codex: it reconciles the
stored definition (`ct_codex-definition`) against the **actual directory tree**
and reports the drift. It is a dated file — `CODEX_AUDIT_<YYYYMMDD>.md` — so runs
are comparable over time. It **proposes**; it never moves files or rewrites the
definition.

## Severity scale

| Severity | Meaning |
|---|---|
| **blocker** | breaks the system's invariants — undefined target, unsortable level, path-length break |
| **warn** | degrades it — drift from the convention that still resolves |
| **info** | a pending decision — cross-field entry, a level approaching a threshold |

## Section skeleton

```markdown
# Codex Audit Report — <codex name>

- Date: <YYYY-MM-DD> · Definition: ct_codex-definition <version> · Root: <path>

## 1. Summary
- Health: <green | amber | red> — <one-line verdict>
- Entries audited: <N> · Findings: <blocker B / warn W / info I>

## 2. Volume (Mengengerüst)
| Level | Estimated | Actual | Δ | Within threshold? |
|---|---|---|---|---|
| L1 …  | …         | …      | … | yes / NO          |

## 3. Axis conformance (per level)
| Level | Lens (defined) | Locator (defined) | Observed | Conform? | Note |
|---|---|---|---|---|---|
| L1 …  | function       | 00–99             | …        | yes / NO | …    |

## 4. Naming convention
- Defined: <convention>
- Conformance: <X%> (<n> of <m> entries)
- Violations: <list, or "none">

## 5. Findings (definition ↔ tree drift)
| ID  | Severity | Where  | Finding                          | Anti-pattern               |
|-----|----------|--------|----------------------------------|----------------------------|
| F-1 | blocker  | L2/ops | `misc/` catch-all                | missing category           |
| F-2 | warn     | L1     | locator type changes mid-level   | unsortable level           |
| F-3 | warn     | L3/x   | depth 6 exceeds path budget      | deep nesting               |
| F-4 | blocker  | —      | 2 entries have no defined home   | undefined target           |
| F-5 | info     | —      | 3 cross-field entries pending    | auto-resolved cross-field  |

## 6. Recommended deltas (proposals — not auto-applied)
| ID  | Change to ct_codex-definition                     | Resolves |
|-----|---------------------------------------------------|----------|
| D-1 | add an explicit category for the `misc/` contents | F-1      |
| D-2 | fix L1 locator to one type                         | F-2      |

## 7. Decision log (consolidated intake)
- <YYYY-MM-DD> — <axis decision captured this session>
```

## How findings are derived

Each finding is the **gap** between a defined axis and what the tree shows,
classified by the [anti-patterns](ref_design-axes.md):

- a folder with no defining category → **missing category** (`misc/`);
- a level whose locator type is inconsistent → **unsortable level**;
- a branch deeper than the path budget → **deep nesting**;
- an entry whose target is not defined → **undefined target** (a blocker — never
  guessed, see [ref_locator-principle](ref_locator-principle.md));
- org-hierarchy used as the backbone → **reorg-fragile backbone**.

The **deltas** are the corrective changes to `ct_codex-definition` — proposed,
each tied to the findings it resolves. Applying one is a design decision (a fresh
`filing-create` pass), not an automatic edit.

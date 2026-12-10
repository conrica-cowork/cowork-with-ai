---
name: ref_design-axes
conrica_dev_id: 20260623-080354713-9m2cMMnoZTYuR
purpose: 'The design framework for a filing system: estimate volume, then choose four
  axes (structure, governance, technology, human factors) and resolve them into one
  naming convention.'
locale: en
lifecycle: o1:new
content_digest: sha256:497fa6606841d22a2f65331d88ba982a30ec1aa58374d99a9701d765d1a0e2b1
---

# REFERENCE — filing / design axes

Every ordering system is designed in **three parts** — a *way of thinking*, not a
fixed rule. The concrete answers are the *results* of the trade-off, cached as a
dir convention for common cases.

| Part | What | Mode |
|---|---|---|
| **1 · Volume (Mengengerüst)** | How large is the demand (actors + volume)? | **estimated** (input) |
| **2 · Axes A–D** | Structure · Governance · Technology · Human factors | **chosen** (draft) |
| **3 · Synthesis (Naming)** | naming congeals every input into *one* string | **resolved** (result) |

## Part 1 — Volume (the pre-step)

You **estimate** the volumes *before* you design; they feed the thresholds and
limits of the axes (locator width · breadth/depth thresholds · actors · platform
limits/storage).

| Size | Drives |
|---|---|
| files per zone · accounts · cases per year | locator width · breadth thresholds · list-view limit |
| users · groups · sites | actors · permission scopes, sites/hub |
| file sizes · storage need · growth | storage cap · width reserve · refactor cost |

## Part 2 — Axes A–D

| Group | Axis | Lead question | Role |
|---|---|---|---|
| **A · Structure** | A1 Category · A2 Locator · A3 Breadth/Depth | Where does it live, how ordered? | **scaffold** (recursive) |
| **B · Governance** | B1 Access · B2 Lifecycle · B3 Mandates | Who may do what, how long, which law? | **rules** |
| **C · Technology** | C1 Platform & mounting | Which limits, which levers? | **reality** (encode/offload) |
| **D · Human factors** | typing effort · branding · memorability · readability · error-tolerance · interop · sort-grouping | What makes a choice *good*? | **quality criteria** |

**Order A → B → C → D.** Scaffold (A) → rules (B) → tech reality (C) → quality
criteria (D).

**Recursion:** the structure axes (A) are recursive — every target folder
(case, account, dossier) runs A1–A3 again with its own category, locator and
breadth/depth.

**Key relationships:**
- **B3 *drives* B2 and *constrains* B1** — mandates (law) are the reason,
  lifecycle and access the implementation.
- **C *enforces* B1/B2** (permissions, retention) and *relieves* A3 / the
  synthesis (versioning, metadata, search). The core question is **"encode vs.
  offload"**.
- **D lies *across* A2 (locator) and the synthesis (naming)** — quality
  criteria, weighted by artifact class.

> In the free codex tier, axis **A** (structure) plus the naming synthesis are
> the working surface; **B/C/D** are summarised here and detailed for the
> operational solo / team tiers and an organisation's own dir layer.

## Part 3 — Synthesis (Naming)

Naming is **not an axis** but the **process that resolves the axes** — at the
end. A name congeals from A2 (locator) · B (markers/bans) · C (allowed
characters) · D (quality). It is a procedure, not a table; a dir convention is
its **cache**. See [ref_naming](ref_naming.md).

## What the axes do *not* model

The axes model **where files live, how they are ordered, protected and named** —
**not** the business processes that *transform* files. Filing **provides** the
input file and **receives** the output; the process in between is out of scope.

## A1 — Category (the lens)

The classification principle — the **lens** the area is seen through. Candidates:
**function** (ISO 15489) · **knowledge** (UDC/DDC) · **value stream** · **process**
· **org-hierarchy** · **lifecycle** · **stakeholder**.

- Choose the lens to fit the content; **function beats org-hierarchy** as a
  backbone (functions survive reorganisations).
- **One lens per level**, held consistently; a change of lens marks a change of
  level.
- Anti-pattern: a `misc/` catch-all (a missing category); org-hierarchy as the
  backbone (breaks on every reorg).

## A3 — Breadth & depth

- **Classification levels few (≤ ~10); instance/leaf levels unbounded** — there
  the locator (people, accounts, files) carries the mass, not folder depth.
- **Depth ≤ ~4 navigated classification levels**; carry mass via files + facets
  in the name, not extra folder tiers.
- Group once a level passes ~30–50 siblings (by letter/year/status) or offload
  the grouping to platform metadata views.
- Anti-pattern: deep nesting "because it's logical" (path-length break);
  hundreds of flat siblings without grouping.

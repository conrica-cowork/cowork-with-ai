---
name: filing-fakten-skeleton
id: 3f043e92-dfb1-40d5-8095-e21cd32c0ba6
version: 0.0.0
description: Filing produces FAKTEN.md as an empty skeleton at <mandate>/FAKTEN.md
  when init-mandate runs. The file's content schema is downstream-extensible — consuming
  skills (cowork-review, vorhabensteuerung, transcript-analysis, billing-audit, ...)
  each own their own sections.
lifecycle: o1:new
locale: en
content_digest: sha256:40fa890973b3417847b206e30572feed7baac585ed686cc4e5a07116c706bf04
---

# filing-fakten-skeleton

The contract Filing produces when it creates a fresh `FAKTEN.md` for a new mandate. Intentionally minimal: Filing owns the **file's existence, location, and empty-skeleton state**; it does **not** own the file's content schema.

## Why this is a "skeleton" contract, not a "schema" contract

In the v0.3 ablage skill, FAKTEN.md was always understood as a **collectively-authored** file: `init-mandate` creates it empty; downstream skills (`cowork-review`, `vorhabensteuerung`, `transcript-analysis`, `billing-audit`, …) append their own sections; no single skill defines the file's overall structure.

Modelling this as a "schema" contract would be wrong — there is no normative schema. Modelling it as a "skeleton" contract captures the actual responsibility: Filing is the **location-owner**; consumers are the **content-owners**.

## What this contract is for

Downstream skills that need to read or write FAKTEN.md should declare `consumes: [filing-fakten-skeleton@<version>]` on their bundle. This gives the artifact index an explicit edge: "this skill depends on Filing having initialized the FAKTEN.md location." If Filing's behaviour ever changes (e.g., FAKTEN.md moves, or init-mandate is renamed), the contract gets bumped and consumer PRs surface the change.

## What this contract is NOT for

- It does NOT specify what sections FAKTEN.md should contain. That's a per-consumer concern.
- It does NOT prescribe a markdown schema for entries — each consumer defines its own.
- It does NOT cover access control or write coordination — that's the transport layer's concern: the connector's STOP-gated `storage_*` tools (`storage_write` → `storage_confirm`); workfolder etiquette in `cowork-filing`.

## Provenance

The governing convention:

> `TASKS.md` und `FAKTEN.md` liegen direkt im Mandats-Ordner (eine Stufe oberhalb der Phasen-Ordner).
>
> 4. `FAKTEN.md` als leeres Skelett
>
> Inhalts-Owner anderer Files (Recherche, Vereinbarungen, Pruefungen, Brand-Profile, etc.) liegen bei den fachlichen Skills; `ablage` ist Konventions-Owner, nicht Inhalts-Owner.

(The mandate briefing is no file skeleton any more — it is a filed `briefing` concern, resolved like any other contract; "none filed" is a valid answer.)

---backmatter---
spec:
  inputs:
  - name: mandate_context
    type: object
    required: true
    description: Context with at least 'mandate' (the mandate-folder identifier, e.g.
      '2603.kurz-bezeichnung'). Filing uses this to compute the file location via
      resolve_path.
  outputs:
  - name: file_path
    type: string
    required: true
    description: Absolute path to FAKTEN.md within the mandate folder.
  - name: skeleton_initialized
    type: boolean
    required: true
    description: True iff the file exists with the empty-skeleton structure filing
      creates (markdown file, no sections — consumers append their own).
  gold_standards:
  - id: GS-1
    description: init-mandate creates <mandate>/FAKTEN.md as an empty markdown file;
      no other init step writes to it. Downstream skills append sections without overwriting
      each other.
  - id: GS-2
    description: The schema of FAKTEN.md sections is NOT owned by filing — each section's
      structure is defined by the skill that writes it. Filing owns only the file's
      existence + location + initial-empty state.
lint_rules:
- id: LR-1
  rule: FAKTEN.md MUST live directly in the mandate folder (one level above phase
    folders) — not in any subfolder.
  severity: error
  finding_code: R-FAKTEN-WRONG-LOCATION
- id: LR-2
  rule: init-mandate MUST NOT write content to FAKTEN.md beyond an empty file — content
    sections are owned by downstream consuming skills.
  severity: warning
  finding_code: R-FAKTEN-CONTENT-IN-INIT
---

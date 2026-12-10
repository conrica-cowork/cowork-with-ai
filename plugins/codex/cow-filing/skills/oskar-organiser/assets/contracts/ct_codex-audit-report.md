---
name: ct_codex-audit-report
id: ca162241-2e25-4cc4-8a6e-bb1386b55500
version: 0.0.0
lifecycle: o1:new
locale: en
description: CODEX_AUDIT_<YYYYMMDD>.md — the regular audit report produced by filing-create.
  Reconciles the ct_codex-definition against the codex's actual directory tree and
  reports health, per-level axis conformance, naming conformance, drift findings (mapped
  to the known anti-patterns) and recommended deltas as proposals. Org-agnostic.
spec:
  inputs:
  - name: codex_definition_ref
    type: string
    required: true
    description: Read-only reference to the ct_codex-definition under audit.
  - name: codex_tree
    type: string
    required: true
    description: The codex's current directory tree / file listing, reconciled against
      the definition.
  outputs:
  - name: health
    type: string
    required: true
    description: Overall verdict — green / amber / red — with a one-line headline.
  - name: volume
    type: list
    required: true
    description: Per level, estimated vs actual counts and whether each stays within
      threshold.
  - name: axis_conformance
    type: list
    required: true
    description: Per level, the defined lens + locator vs what is observed in the
      tree, and whether it conforms.
  - name: naming_conformance
    type: object
    required: true
    description: The defined convention, the conformance rate, and the violating entries.
  - name: findings
    type: list
    required: true
    description: Definition↔tree drift, each with id, severity (blocker/warn/info),
      location, description and the anti-pattern it matches.
  - name: deltas
    type: list
    description: Recommended changes to the ct_codex-definition — proposals, never
      auto-applied.
  - name: decision_log
    type: list
    description: The consolidated intake / axis decisions captured, appended with
      date — the design audit trail.
  gold_standards:
  - id: GS-1
    description: The report proposes deltas; it never rewrites the ct_codex-definition
      or moves files automatically.
  - id: GS-2
    description: Every finding maps to a named anti-pattern and a severity, so the
      report is actionable, not a wall of text.
  - id: GS-3
    description: An undefined or ambiguous target is a blocker finding, never silently
      resolved.
content_digest: sha256:b6050acc2d23e9b99a6c721391406119e6587d1432f649cdeaaf06c353a6ab6d
---

# Contract: ct_codex-audit-report

The **regular audit report** the `filing-create` mode emits when it audits a
codex. It reconciles the stored `ct_codex-definition` (the design decisions)
against the codex's **actual directory tree**, and reports where the two have
drifted — mapped to the known filing anti-patterns — with recommended deltas as
**proposals**.

## Why a report contract

A process skill audits **regularly**, so its output must be a durable, comparable
artifact: a dated `CODEX_AUDIT_<YYYYMMDD>.md` whose sections are stable from run
to run, letting a reader diff this month's health against last month's. Modelling
it as a contract fixes that shape.

## Layout

The literal section skeleton lives in
the filing skill's `ref_audit-report` reference — Summary,
Volume, Axis conformance, Naming, Findings, Recommended deltas, Decision log.

## Hard boundaries

The audit **proposes**, it does not act: no file is moved and the definition is
not rewritten by the audit. Applying a delta is a `filing-create` design decision
(it updates `ct_codex-definition`); a placement is `filing-apply`'s job.

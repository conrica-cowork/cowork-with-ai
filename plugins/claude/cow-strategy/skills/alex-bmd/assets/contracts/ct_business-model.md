---
name: ct_business-model
id: b65f2a7b-e311-4226-9125-f2f3307ec5c6
version: 0.0.0
description: BUSINESS-MODEL master contract — the aggregation a bmd engagement produces
  across the four layers (Process / Flow / Models / Scrutiny). Early cut per the v0.3
  Stage-2 sketch.
lifecycle: o1:new
locale: de-CH
spec:
  inputs:
  - name: mandant
    type: string
    required: true
    description: Mandat / engagement this business model belongs to.
  - name: flow
    type: enum
    values:
    - startup
    - kmu
    - konzern
    - plattform
    - sustainability
    required: true
    description: Engagement-flow that drives which Ring-2/3 frameworks join the Ring-1
      backbone.
  - name: positioning_ref
    type: string
    required: true
    description: Read-only reference to the consumed POSITIONING (Käufer-Rolle als
      WEN for the customer-segment anchor).
  - name: profil_ref
    type: string
    required: false
    description: Read-only reference to the consumed PROFIL (Mandats-Historie as evidence).
  - name: persona_ref
    type: string
    required: false
    description: Optional read-only PERSONA reference (application bmc-customer-segment).
  outputs:
  - name: status
    type: enum
    values:
    - in-progress
    - living
    - approved
    required: true
    description: Lifecycle of the model aggregation.
  - name: flow_stage
    type: enum
    values:
    - ideation
    - research
    - outline
    - test
    - solid
    required: true
    description: Current Process phase (the four-layer Process axis).
  - name: bmc_instance
    type: object
    required: true
    description: Models layer — the Business Model Canvas instance (9 blocks).
  - name: vpc_instance_set
    type: list
    required: false
    description: Models layer — Value Proposition Canvas instances (one per customer
      segment).
  - name: jtbd_interview_protocols
    type: list
    required: false
    description: Models layer — Jobs-to-be-Done / Switch-interview protocols.
  - name: scrutiny_log
    type: list
    required: true
    description: Scrutiny layer — per-stage-transition pass log (date, finding, correction
      iterations); one entry per the five mandatory gates.
    item_shape:
    - name: stage
      type: string
      required: true
    - name: passed
      type: boolean
      required: true
    - name: date
      type: string
      required: true
  gold_standards:
  - id: GS-1
    description: Every stage transition has a Scrutiny gate pass recorded before the
      next phase (no phase-jump without scrutiny).
  - id: GS-2
    description: The four layers stay orthogonal — Process describes how work runs,
      Models supply substance, Flow sequences, Scrutiny gates; no layer-leakage.
lint_rules:
- id: LR-1
  rule: scrutiny-gate-before-stage-transition
  description: Each flow_stage advance must be preceded by a passed scrutiny_log entry
    for the exited stage.
  severity: error
  finding_code: R-BMD-GATE-MISSING
- id: LR-2
  rule: ring1-backbone-present
  description: A model at flow_stage outline or later must carry a bmc_instance (Ring-1
    backbone is always present).
  severity: warning
  finding_code: R-BMD-BACKBONE-MISSING
content_digest: sha256:346a7abfef96be8ffd1994ed182eb3ec90959e3300b3199520e930c5cbbf18b1
---

# Contract: ct_business-model (BUSINESS-MODEL)

The aggregation a `bmd` engagement produces across its four orthogonal layers
(**Process / Flow / Models / Scrutiny**). A producer (the `bmd` skill) builds a
BMC instance plus optional VPC/JTBD instances, advances through the five Process
phases, and records a Scrutiny pass-log per stage transition.

> **Stage note.** The v0.3 source (`bok/bmd/schnittstellen.md`) is explicit that
> no formal `BUSINESS-MODEL` master contract was cut in Stage-1b — it was
> planned as a Stage-2 `contract-design` output, with only *indicative* fields
> sketched. This artifact lands that sketch as an **early (`o1:new`) contract**
> so downstream skills have a stable id to reference; the spec is expected to
> firm up once a pilot mandate shows which fields are load-bearing.

---
name: ct_content-plan
id: b7bf6784-517f-4def-b38d-19937ccb4326
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: CONTENT_PLAN.md — Editorial Calendar, Auftritts-Pipeline, Auftritts-Folge-Aktivitäten
  (owned by content-plan).
spec:
  inputs:
  - name: strategy_ref
    type: string
    required: true
    description: Read-only CONTENT_STRATEGY — pillars/personas.
  outputs:
  - name: editorial_calendar
    type: list
    required: true
    description: Einträge mit Datum, Kanal, Persona, Funnel, Pillar, Format, Takeaway,
      Status.
  - name: auftritts_pipeline
    type: list
    description: Externe Bühnen mit Host, Typ, Zielgruppe, Deadline, Takeaway, Status,
      nächster Schritt.
  - name: auftritts_folge
    type: list
    description: Pre/Live/Post-Aktivitäten je Auftritt.
  gold_standards:
  - id: GS-1
    description: Pipeline ist keine Wunschliste — jeder Eintrag hat Status und nächsten
      Schritt.
content_digest: sha256:7d431f1ee0828463849e4319ef538684005fdfe4d635acabaf267955be676dce
---

# Contract: ct_content-plan

Produced by the content-plan skill (Owner-File).

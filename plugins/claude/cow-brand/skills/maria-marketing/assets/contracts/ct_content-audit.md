---
name: ct_content-audit
id: 08f7309a-7363-45c9-bff9-d4ee9936cac0
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: CONTENT_AUDIT_<YYYYMMDD>.md — Auswertung vergangener Beiträge, Themenlücken,
  Strategie-Delta (owned by content-plan).
spec:
  inputs:
  - name: plan_ref
    type: string
    description: Read-only CONTENT_PLAN / past posts.
  outputs:
  - name: befunde
    type: list
    required: true
    description: Je Beitrag eine Bewertung KEEP / UPDATE / MERGE / KILL mit Begründung.
  - name: themenluecken
    type: list
    description: Unbesetzte Pillar-/Persona-Felder.
  - name: strategie_delta
    type: string
    description: Vorgeschlagene Strategy-Anpassung als Vorschlag, kein Auto-Write.
  gold_standards:
  - id: GS-1
    description: Audit liefert Vorschläge; keine automatische Pillar-/Persona-Änderung.
content_digest: sha256:d0da55b8c496dd06f0afd90bf0d7a8add19c298411d1c828ac72c2018f2e813a
---

# Contract: ct_content-audit

Produced by the content-plan skill (Owner-File).

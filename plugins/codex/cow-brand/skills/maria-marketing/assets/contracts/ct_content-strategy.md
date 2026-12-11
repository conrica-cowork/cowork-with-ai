---
name: ct_content-strategy
id: 325021e1-6238-437d-a384-68be44797786
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: CONTENT_STRATEGY.md — Pillars, Personas, Funnel, Kanäle, KPIs, Anti-Liste
  (owned by content-plan).
spec:
  inputs:
  - name: profil_ref
    type: string
    description: Read-only PROFIL/PERSONA substance.
  - name: brand_ref
    type: string
    description: Read-only brand voice — Onlyness, target_buyer, Anti-Liste.
  outputs:
  - name: pillars
    type: list
    required: true
    description: Content-Pillars.
  - name: personas
    type: list
    required: true
    description: Ziel-Personas / Buyer-Match.
  - name: funnel
    type: string
    description: Funnel-Stufen.
  - name: kanaele
    type: list
    description: Aktive Kanäle.
  - name: kpis
    type: list
    description: Messgrößen.
  - name: anti_liste
    type: list
    description: Themen/Formulierungen, die vermieden werden.
  gold_standards:
  - id: GS-1
    description: Pillars und Personas aus profil/brand abgeleitet, nicht erfunden.
content_digest: sha256:62158e6ee839f2b15cd5c8102c75685d9e9b0f7bca6ae6ac56143a077b35d856
---

# Contract: ct_content-strategy

Produced by the content-plan skill (Owner-File).

---
name: ct_research-industry
id: ac7de3f1-bf68-4b66-a20e-8f280d76007a
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: <account>/recherche/branchen/<branche>.md — Branchen-Profil (Marktdynamik,
  Player-Map, Regulatorik, beobachtete Themen; primär Notiz-Sammlung, INTERN). Owned
  by third-party-research.
spec:
  inputs:
  - name: material
    type: string
    description: Read-only Markt-Notizen, Reports, beobachtete Mandats-Themen oder
      direktes User-Material zur Branche.
  outputs:
  - name: stammdaten
    type: object
    required: true
    description: Branchen-Name, Definitions-Grenzen.
  - name: marktdynamik
    type: list
    description: Trends, Treiber, Disruptoren.
  - name: player_map
    type: list
    description: Hauptakteure, Marktanteile sofern bekannt.
  - name: regulatorisches_umfeld
    type: list
    description: Regulatorische Rahmenbedingungen der Branche.
  - name: beobachtete_themen
    type: list
    description: Was in unseren Mandaten wiederholt vorkommt.
  gold_standards:
  - id: GS-1
    description: Branchen-Profile sind weniger formalisiert (Notiz-Sammlung); Detailtiefe
      wächst mit Mandats-Bezug. Quellen je Eintrag benennen.
  - id: GS-2
    description: INTERN-Header Pflicht; kein automatisches Löschen — Pflege-Audit
      erzeugt nur Vorschläge.
content_digest: sha256:b0d9310bb93cd0691bb55050f274188abf74b6e31c134e5f1e00188d38e9e82f
---

# Contract: ct_research-industry

Produced by the third-party-research skill (Owner-File). Branchen-Profil unter
`<account>/recherche/branchen/<branche>.md` — primär Notiz-Sammlung. INTERN —
nicht für externe Weitergabe.

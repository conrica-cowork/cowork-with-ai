---
name: ct_research-company
id: 75050a01-5442-41d4-9aa3-9e84acdb1abe
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: <account>/recherche/firmen/<firma>.md — akkumuliertes Firmen-Profil (Stammdaten,
  Strategie-Hinweise, Strukturen, Köpfe, operative Drucklage, Mandats-Geschichte;
  INTERN). Owned by third-party-research.
spec:
  inputs:
  - name: material
    type: string
    description: Read-only Gespräche, Reports, öffentliche Quellen oder direktes User-Material
      zur Firma.
  - name: account_context
    type: string
    required: true
    description: Account-Kontext (E-Mail-Domain), bestimmt die Account-Stufe der Ablage.
  outputs:
  - name: stammdaten
    type: object
    required: true
    description: Offizieller Name, Branche, Sitz, Größe, juristische Form.
  - name: strategie_hinweise
    type: list
    description: Strategie-Hinweise aus Gesprächen, Reports, öffentlichen Quellen.
  - name: koepfe
    type: list
    description: Verknüpfte Personen-Profile mit Rolle (Verweis auf ct_research-person).
  - name: operative_drucklage
    type: list
    description: Restrukturierungen, Quartalsdruck, ERP-Einführungen — laufend nachgeführt.
  - name: mandats_geschichte
    type: list
    description: Welche Mandate, welche Phasen, welche Resultate.
  gold_standards:
  - id: GS-1
    description: Mergen statt Überschreiben; operative Drucklage laufend nachführen,
      Quellen je Hinweis benennen.
  - id: GS-2
    description: INTERN-Header Pflicht; Köpfe verweisen auf die zugehörigen Personen-Profile,
      duplizieren deren Hypothesen nicht.
content_digest: sha256:e9bda59a35c670f689556e220801f3280dbdfa844bda32696ce280f2e956adbd
---

# Contract: ct_research-company

Produced by the third-party-research skill (Owner-File). Akkumuliertes
Firmen-Profil unter `<account>/recherche/firmen/<firma>.md`. INTERN — nicht für
externe Weitergabe.

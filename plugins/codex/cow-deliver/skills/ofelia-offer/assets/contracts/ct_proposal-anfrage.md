---
name: ct_proposal-anfrage
id: 27a86e7a-7e9b-45dd-9059-4fae71ba96bf
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: ANGEBOT-ANFRAGE.md — Auftraggeber, Ausgangslage, Ziele, Ergebnisse, Erfolgsfaktoren,
  Rahmenbedingungen, Termine (owned by proposal-creation; erstes Angebotsdokument).
spec:
  inputs:
  - name: discovery_ref
    type: string
    required: true
    description: Read-only Discovery-Destillation (ANGEBOTSGRUNDLAGE / INTERN-DISCOVERY-AUSWERTUNG)
      aus transcript-analysis, oder direkte Angaben vom User.
  - name: fakten_ref
    type: string
    description: Read-only FAKTEN.md — Personen, Firmen, Orte, Termine zur Pruefung.
  outputs:
  - name: auftraggeber
    type: string
    required: true
    description: Name, Funktion, Unternehmen, Kontakt.
  - name: ausgangslage
    type: string
    required: true
    description: Situation des Kunden, Kontext, Druck, Anlass.
  - name: ziele
    type: list
    required: true
    description: Was nach dem Mandat anders sein soll (3-5, nummeriert).
  - name: ergebnisse
    type: list
    required: true
    description: Greifbare Outputs des Mandats.
  - name: erfolgsfaktoren
    type: list
    description: Was stimmen muss, damit es gelingt.
  - name: rahmenbedingungen
    type: string
    description: Mandatstyp, Zielgruppe, Format, Dauer, Ort, Budget-Indikation, Signalwirkung.
  - name: termine
    type: list
    description: Meilensteine mit Datum und Status.
  gold_standards:
  - id: GS-1
    description: Inhalte aus ANGEBOTSGRUNDLAGE / INTERN-DISCOVERY-AUSWERTUNG destillieren,
      nicht 1:1 kopieren; nicht geklaerte Felder «Noch offen» markieren statt erfinden.
  - id: GS-2
    description: Namen, Orte, Produkte/Brands und Termine gegen FAKTEN.md pruefen,
      bevor das Dokument als pruefbereit gilt.
content_digest: sha256:4be13fb4243b4243749c976f489f66b51c451c7f6c5309a8e3ea27a41834c5f4
---

# Contract: ct_proposal-anfrage

Produced by the proposal-creation skill (Owner-File `ANGEBOT-ANFRAGE.md`). Erstes
und verbindlich vorgelagertes Dokument der Reihenfolge ANFRAGE → KONZEPT →
VORGEHEN → KOMMERZIELL.

---
name: ct_proposal-kommerziell
id: 1cb6a6f8-eff6-4b22-84c7-4882da199485
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: ANGEBOT-KOMMERZIELL.md — Leistungsumfang, Aufwandschaetzung, Konditionen,
  Zahlungsbedingungen (owned by proposal-creation; abhaengig von KONZEPT + VORGEHEN).
spec:
  inputs:
  - name: konzept_ref
    type: string
    required: true
    description: Read-only ANGEBOT-KONZEPT.md — Leistungsumfang-Basis.
  - name: vorgehen_ref
    type: string
    required: true
    description: Read-only ANGEBOT-VORGEHEN.md — Phasen und Lieferobjekte.
  - name: preisansatz
    type: string
    description: Preisansatz / Budget-Indikation vom User — vor finalem Output zwingend.
  outputs:
  - name: leistungsumfang
    type: list
    required: true
    description: Was ist enthalten (Aufzaehlung)?
  - name: aufwandschaetzung
    type: list
    required: true
    description: Tabelle Leistung | Person | Aufwand | Ansatz | Betrag.
  - name: konditionen
    type: string
    description: Gueltigkeit, Inkl./Exkl., Reisespesen.
  - name: zahlungsbedingungen
    type: string
    description: Faelligkeit, Rechnungsstellung.
  gold_standards:
  - id: GS-1
    description: Preise IMMER vom User bestaetigen lassen — der Skill schlaegt vor,
      der User entscheidet; nie blind kalkulieren.
  - id: GS-2
    description: KOMMERZIELL nicht beginnen ohne KONZEPT und VORGEHEN; bei Budget-Indikation
      Aufwand daran orientieren.
content_digest: sha256:3ea11a9cd501109d979bd8152c1a86c42a15d136aa11755bb11de5f5f07bd82b
---

# Contract: ct_proposal-kommerziell

Produced by the proposal-creation skill (Owner-File `ANGEBOT-KOMMERZIELL.md`).
Letztes Dokument der Reihenfolge ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL;
abhaengig von `ANGEBOT-KONZEPT.md` und `ANGEBOT-VORGEHEN.md`.

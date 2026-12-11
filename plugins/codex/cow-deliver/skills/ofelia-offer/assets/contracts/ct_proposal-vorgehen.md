---
name: ct_proposal-vorgehen
id: 92ee8b80-bf49-488a-9bd3-2ae07d476427
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: ANGEBOT-VORGEHEN.md — Projektphasen, Meilensteine, Zusammenarbeit, Vorbereitungsauftraege
  (owned by proposal-creation; abhaengig von ANFRAGE).
spec:
  inputs:
  - name: anfrage_ref
    type: string
    required: true
    description: Read-only ANGEBOT-ANFRAGE.md (mindestens als Entwurf) — Ergebnisse
      und Termine.
  outputs:
  - name: projektphasen
    type: list
    required: true
    description: Typisch Vorbereitung → Durchfuehrung → Nachbereitung.
  - name: meilensteine
    type: list
    required: true
    description: Was wird wann geliefert (Meilensteine und Lieferobjekte)?
  - name: zusammenarbeit
    type: string
    description: Ansprechpersonen, Abstimmungsrhythmus, Werkzeuge.
  - name: vorbereitungsauftraege
    type: string
    description: Was go beyond vom Kunden braucht und was go beyond vorbereitet.
  gold_standards:
  - id: GS-1
    description: Stil kurz und operativ, ohne Werbung — der Kunde soll sehen, was
      passiert, nicht warum es toll ist.
  - id: GS-2
    description: Ansprechpersonen, Rollen, Meilensteine und Orte gegen FAKTEN.md pruefen.
content_digest: sha256:c419ab9c9d4464dc561a4daafd6b64a78d5188a6fa3e49ca83f67a5e053238ed
---

# Contract: ct_proposal-vorgehen

Produced by the proposal-creation skill (Owner-File `ANGEBOT-VORGEHEN.md`). Drittes
Dokument der Reihenfolge ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL; beschreibt den
Ablauf der Zusammenarbeit ab Auftragserteilung.

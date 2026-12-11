---
name: ct_research-person
id: c2889cb6-e444-4966-b323-0d8e18929b89
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: <account>/recherche/personen/<vorname-nachname>.md — akkumuliertes Personen-Profil
  (Riemann-Thomann/DISC-Hypothesen, Sentiment-Verlauf, Beziehungs-Stand, Begegnungs-Log;
  INTERN, mit [PRIVAT — Diskretion]-Markierungen). Owned by third-party-research.
spec:
  inputs:
  - name: profilhypothesen
    type: string
    description: Read-only INTERN-PROFILHYPOTHESEN-Vorschlag aus transcript-analysis
      oder direktes User-Material (primärer Trigger).
  - name: account_context
    type: string
    required: true
    description: Account-Kontext (E-Mail-Domain), bestimmt die Account-Stufe der Ablage.
  outputs:
  - name: profilhypothesen_rt
    type: list
    required: true
    description: Riemann-Thomann-Pole-Skala mit Anteilen, Konfidenz und Belegen (Backbone,
      immer).
  - name: profilhypothesen_disc
    type: list
    description: DISC-Stil-Tendenz mit Konfidenz und Belegen (Sales-Layer, nur bei
      Sales-Sub-Modi).
  - name: sentiment_verlauf
    type: list
    description: Chronologisch verdichteter Russell-Quadrant-Verlauf je Sitzung (Wendepunkte,
      Bezugspunkt, Quelle).
  - name: beziehungs_stand
    type: string
    description: Vertrauen, Sympathie, Beziehungsphase, Drift.
  - name: begegnungs_log
    type: list
    required: true
    description: Tabelle Datum, Sub-Modus, Mandat/Anlass, Quelle — lückenlos je Aktualisierung.
  - name: diskretion
    type: list
    description: '[PRIVAT — Diskretion]-Markierungen: was nie extern erwähnen.'
  gold_standards:
  - id: GS-1
    description: Hypothesen statt Diagnosen — jede Hypothese mit Konfidenz und konkretem
      Beleg, nie Persönlichkeitsdiagnose.
  - id: GS-2
    description: Mergen statt Überschreiben; Konflikte zwischen Sitzungen bleiben
      sichtbar (Konflikt-Sektion), werden nicht harmonisiert.
  - id: GS-3
    description: INTERN-Header und [PRIVAT — Diskretion]-Markierungen sind Pflicht;
      externe Verwendung nur über cowork-review.
content_digest: sha256:24b6abca42260e2d0cbe15aaefd5e2a5a5df584e7b668cbf262b55fd7b3adfbd
---

# Contract: ct_research-person

Produced by the third-party-research skill (Owner-File). Akkumuliertes
Personen-Profil unter `<account>/recherche/personen/<vorname-nachname>.md`. INTERN
— nicht für externe Weitergabe; sensitive Aussagen mit `[PRIVAT — Diskretion]`.

---
name: ct_transcript-profile-hypotheses
id: 2adf92cd-2d94-4837-8049-3a4b422ad313
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: Profilhypothesen je Person (intern) — Riemann-Thomann-Backbone, in Sales
  additiv DISC; mit Beleg und Konfidenz.
spec:
  inputs:
  - name: transcript
    type: string
    required: true
    description: Quell-Transkript.
  outputs:
  - name: rt_hypothesen
    type: list
    required: true
    description: Pol-Hypothese je Person mit Beleg + Konfidenz.
  - name: disc_tendenz
    type: list
    description: DISC-Stil je Person (nur Sales).
  - name: stresssignale
    type: list
    description: Signal/Trigger/Beleg je Person.
  - name: umgang_empfehlung
    type: string
    description: Empfehlung für Umgang je Person.
  gold_standards:
  - id: GS-1
    description: Hypothesen, nie Diagnosen — mit Beleg und Konfidenz; RT und DISC
      getrennt.
content_digest: sha256:bea2e33881e72491d5b5ff95c46ac452cdea2294bcd17ad51ccbd9bb2b519f3b
---

# Contract: ct_transcript-profile-hypotheses

Profilhypothesen je Person (intern) — Riemann-Thomann-Backbone, in Sales additiv DISC; mit Beleg und Konfidenz. Produced by the transcript-analysis skill (one of its five mandatory per-transcript outputs).

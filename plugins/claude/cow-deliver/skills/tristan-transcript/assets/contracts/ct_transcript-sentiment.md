---
name: ct_transcript-sentiment
id: 52526626-df95-491a-923d-412ccce2f85c
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: Sentiment-Analyse eines Transkripts (intern) — Russell-Circumplex-Backbone,
  in Sales additiv SPIN/MEDDIC.
spec:
  inputs:
  - name: transcript
    type: string
    required: true
    description: Quell-Transkript.
  - name: theme
    type: enum
    required: true
    description: Thema des Gesprächs.
  outputs:
  - name: quadrant_mapping
    type: string
    required: true
    description: Russell-Quadrant je Person mit Zeitstempel.
  - name: tonalitaetsverlauf
    type: string
    description: Quadranten-Wanderung über die Sitzung.
  - name: spannungsfelder
    type: string
    description: Themen mit Reibung.
  - name: rote_flaggen
    type: string
    description: Widersprüche, Entscheidungsohnmacht.
  - name: handlungsempfehlungen
    type: string
    description: Was bei Folgekontakt beachten.
  gold_standards:
  - id: GS-1
    description: Jede Aussage mit Zeitstempel belegt; keine Zitate erfinden.
content_digest: sha256:99e631b9bbe96691c56c7682376c65afdf3f15bfc5db992dca5ff2f57e6ba087
---

# Contract: ct_transcript-sentiment

Sentiment-Analyse eines Transkripts (intern) — Russell-Circumplex-Backbone, in Sales additiv SPIN/MEDDIC. Produced by the transcript-analysis skill (one of its five mandatory per-transcript outputs).

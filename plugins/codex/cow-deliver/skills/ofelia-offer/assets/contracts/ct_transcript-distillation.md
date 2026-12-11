---
name: ct_transcript-distillation
id: d15f80fc-80b7-4488-9c81-ee8f15aa16d7
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: Fachliche Destillation eines Transkripts (extern) — Kontext, Kerninhalte,
  explizite Aussagen, offene Punkte, nächste Schritte.
spec:
  inputs:
  - name: transcript
    type: string
    required: true
    description: Quell-Transkript (VTT/DOCX/TXT).
  - name: theme
    type: enum
    required: true
    description: Sales | Mandat | Beziehungspflege.
  outputs:
  - name: kontext_rahmen
    type: string
    required: true
    description: Art, Datum, Dauer, Personen, Anlass.
  - name: kerninhalte
    type: string
    required: true
    description: Inhaltlich Besprochenes, nach Themen geordnet.
  - name: explizite_aussagen
    type: string
    required: true
    description: Zahlen, Termine, Entscheide, Vereinbarungen.
  - name: offene_punkte
    type: string
    description: Ungeklärtes.
  - name: naechste_schritte
    type: string
    description: Wer, was, wann.
  gold_standards:
  - id: GS-1
    description: Transkript-Treue — Aussagen werden aus dem Material belegt.
content_digest: sha256:e665a073c43098c00551c871312b67dfb71f06a147d6d2b10341148c1e08e10a
---

# Contract: ct_transcript-distillation

Fachliche Destillation eines Transkripts (extern) — Kontext, Kerninhalte, explizite Aussagen, offene Punkte, nächste Schritte. Produced by the transcript-analysis skill (one of its five mandatory per-transcript outputs).

---
name: ref_modus-generate
conrica_dev_id: 20260715-115050054-1u1LCGXwvFXEt
description: Modus GENERATE erzeugt aus einem strukturierten Interview eine Voice-Charter
  samt Guidelines und kuratierten Gold-Standards und prüft das Ergebnis per Selbst-Audit.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:95b2ddba07115f4bc61eb077172febf9c778edbee5f9a8389488069232c39952
---

# Modus GENERATE

Erzeuge eine Voice-Charter aus einem Interview.

## Eingang

- Interview-Antworten (siehe [ref_interview](ref_interview.md)).
- Optional: bestehende Marken-Artefakte als Kontext.

## Ablauf

1. Interview führen — strukturierte Fragen aus [ref_interview](ref_interview.md); keine Frage überspringen.
2. Synthese — Antworten zu Invarianten und Soll-Regeln verdichten.
3. Gold-Standards wählen — 3–5 Vorher/Nachher-Paare kuratieren.
4. Charter schreiben — voice-charter.md nach Schema; Invarianten zuerst.
5. Guidelines ableiten — voice-guidelines.md als Langfassung.
6. Selbst-Audit — Modus AUDIT auf die Beispiele anwenden; bei Invarianten-Verstoss zurück zu Schritt 2.

## Ausgang

- voice-charter.md (Single Source of Truth).
- voice-guidelines.md (Langfassung).
- voice-examples.md (kuratierte Beispiele).

## Verweise

- [ref_interview](ref_interview.md), [ref_generation](ref_generation.md), [ref_goldstandard](ref_goldstandard.md).

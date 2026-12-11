---
name: ast_aufgaben
description: Aufgaben-Vorlage — Übungen und Praxis-Aufträge für Trainings, je Aufgabe
  mit Bloom-Bezug, Auftrag, Sozialform, Zeit und Erfolgskriterium.
locale: de-CH
lifecycle: o1:new
conrica_dev_id: 20260626-075933005-4kKhKK6ktsX54
asset_type: other
content_digest: sha256:cc8273924a6bc5db972ecf54dd717e683226a90b4372a54a745111791697c096
---

# Aufgaben & Übungen

## Description

Die Übungs-/Anwendungs-Vorlage der Lern-Overlay (Training/Seminar) — der **Anwenden**-Teil, der
ein Wissens-Training in ein Kompetenz-Training verwandelt. Je Aufgabe: der Bezug zum Bloom-Lernziel,
der konkrete Auftrag, Sozialform, Zeit, Material und das **Erfolgskriterium** (woran sieht man, dass
die Aufgabe gelöst ist).

## Usage

Pro Lernziel mindestens eine Aufgabe; die Aufgabe muss die **Bloom-Stufe des Lernziels** treffen
(Verstehen-Aufgabe für ein Verstehen-Ziel, Anwenden-Aufgabe für ein Anwenden-Ziel). Faustregel:
Anwenden ≥ 30 % der Trainingszeit. `{{Platzhalter}}` ersetzen. Lernziele aus [`ref_bloom-lernziele`](../references/ref_bloom-lernziele.md).

## Aufgabe {{Nr}} — {{Titel}}

- **Bloom-Lernziel-Bezug:** {{Lernziel-Verb + Inhalt, z.B. »anwenden: Konfliktgespräch nach X führen«}}
- **Bloom-Stufe:** {{Erinnern / Verstehen / Anwenden / Analysieren / Bewerten / Erschaffen}}
- **Auftrag (wörtlich):** «{{klare Aufgabenstellung}}»
- **Sozialform:** {{Einzel / Paar / Kleingruppe}}
- **Zeit / Material:** {{20 min}} · {{Fallblatt, Rollenkarten}}
- **Erfolgskriterium / Musterlösung:** {{woran erkennbar, dass gelöst}}
- **Feedback/Korrektur:** {{Live-Korrektur / Peer-Feedback / Musterlösung}}

*(Block je Aufgabe wiederholen.)*

## Prüfpunkte vor Freigabe

- [ ] Jede Aufgabe trifft die Bloom-Stufe ihres Lernziels
- [ ] Auftrag eindeutig formuliert; Erfolgskriterium beobachtbar
- [ ] Anwenden ≥ 30 % der Trainingszeit
- [ ] Feedback-/Korrektur-Mechanismus je Aufgabe gesetzt

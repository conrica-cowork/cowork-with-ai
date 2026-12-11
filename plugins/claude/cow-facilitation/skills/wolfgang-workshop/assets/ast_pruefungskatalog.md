---
name: ast_pruefungskatalog
description: Prüfungskatalog-Vorlage — Fragen für den Lernerfolgs-Check eines Trainings,
  je Frage mit Bloom-Stufe, Fragetyp und Bewertungsraster.
locale: de-CH
lifecycle: o1:new
conrica_dev_id: 20260626-075933005-D8DUw27X8ZNEo
asset_type: other
content_digest: sha256:140cb5f8b412513fa3fda411314869467dabe3014b42b90dff4120dcb46dfca7
---

# Prüfungs- / Fragenkatalog

## Description

Die Lernerfolgs-Check-Vorlage der Lern-Overlay — prüft, ob die **Bloom-Lernziele** erreicht sind.
Je Frage: der Lernziel-Bezug, die Bloom-Stufe, der Fragetyp (geschlossen / offen / praktisch) und
ein **Bewertungsraster** (was eine gute Antwort ausmacht). Der Check koppelt zurück auf die
Lernziele — gemessen wird Wissen/Können, nicht Zufriedenheit (Kirkpatrick L2, nicht L1).

## Usage

Pro Lernziel mindestens eine Prüffrage **auf der Bloom-Stufe des Ziels** (ein Anwenden-Ziel braucht
eine praktische/Anwendungs-Frage, kein Faktenabfragen). Mischung aus geschlossenen (schnell) und
offenen/praktischen (aussagekräftig) Fragen. `{{Platzhalter}}` ersetzen.

## Frage {{Nr}}

- **Bloom-Lernziel-Bezug:** {{Lernziel}}
- **Bloom-Stufe:** {{Erinnern / Verstehen / Anwenden / Analysieren / Bewerten / Erschaffen}}
- **Fragetyp:** {{Multiple-Choice / offen / praktische Demonstration / Fallaufgabe}}
- **Frage:** {{…}}
- **Erwartete Antwort / Bewertungsraster:** {{Kriterien einer guten Antwort; bei MC die richtige Option + Distraktoren}}
- **Punkte / Schwelle:** {{z.B. 2 Pkt; bestanden ab …}}

*(Block je Frage wiederholen.)*

## Auswertung

- **Bestanden, wenn:** {{Schwelle über alle Lernziele}}
- **Bei Nicht-Erreichen:** {{Nachbearbeitung / Transfer-Auftrag / Wiederholung}}

## Prüfpunkte vor Freigabe

- [ ] Jedes Lernziel hat mind. eine Frage auf seiner Bloom-Stufe
- [ ] Anwenden-/Analysieren-Ziele werden praktisch geprüft (nicht nur Faktenabfrage)
- [ ] Bewertungsraster je offene Frage vorhanden
- [ ] Schwelle/Bestehensgrenze definiert; Konsequenz bei Nicht-Erreichen gesetzt

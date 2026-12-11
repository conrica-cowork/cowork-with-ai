---
name: transcript-analysis-aktivierung
date: 2026-05-31
content_digest: sha256:543b3d4097d248f3436aaefe075fe71bcbde5ecb56f18ab6d03b14c2f243f490
---

# transkript-analyse — Aktivierung

Quelle fuer die Trigger-Liste und die Konflikt-Abgrenzung zu Nachbar-Skills.

## Triggert bei

- Transkript einer Sales-, Mandat- oder Beziehungs-Sitzung wird hochgeladen.
- Direkter User-Trigger: "Wertet dieses Transkript aus", "Discovery-Auswertung", "Verhandlungs-Notizen", "Workshop-Doku", "Coffee-Call-Notizen", "Sentiment", "Profil dieser Person".
- VTT/DOCX/TXT-File mit Gespraech als primaeren Input.

## Triggert nicht bei

- Eigene Notizen ohne Transkript-Charakter — kein systematischer Output noetig.
- Reine Inhaltszusammenfassung ohne Sentiment/Profil — User will nur Kerninhalt; direkt antworten.
- Fertiges Konzept-Dokument — gehoert zu Fach-Skills.

## Abgrenzungs-Test

transkript-analyse ist Task-Skill mit drei Themen (Sales, Mandat, Beziehungspflege) und je 3-5 Sub-Modi. In-Scope: VTT/DOCX/TXT-Transkripte mit Pflicht-Outputs Destillation (extern), Sentiment, Profilhypothesen, FAKTEN-Vorschlag, TASKS-Vorschlag plus Sub-Modus-spezifische Zusatz-Outputs additiv. Out-of-Scope: Angebotserstellung (`angebotserstellung`), Konzeptarbeit (Fach-Skills), Eigennamen-Verifikation (`cowork-review`), Pflege akkumulierter Personen-Profile (`recherche-dritte`).

---
name: third-party-research-aktivierung
date: 2026-06-05
content_digest: sha256:3c73a99afab5a2876b0faaf9ff13eb1b001d729bf9cc6e2fe423f5980abec6a2
---

# third-party-research — Aktivierung

Wann der Skill triggert. Quelle fuer Description-Trigger-Liste und Konflikt-Abgrenzung gegen profile und transcript-analysis.

## Automatisch

`<account>/recherche/personen|firmen|branchen/`-Profile aktualisieren, wenn:

- ein Profilhypothesen-Vorschlag aus `tristan-transcript` vorliegt: «Profil von X aktualisieren mit Hypothesen aus Sitzung Y», «Profile aus Workshop XY akkumulieren»;
- eine direkte User-Anfrage zu Person, Firma oder Branche kommt: «Profil von [Name] anzeigen / aktualisieren / anlegen», «Beziehungs-Stand zu [Name]», «Firma [X] nachfuehren», «Branchen-Notizen zu [Y]»;
- Vorbereitung auf ein Gespraech ansteht: «Was wissen wir ueber [Name] vor naechstem Coffee?», «Profil [Name] vor Verhandlung»;
- die Pflege-Routine greift: «Welche Profile sind veraltet?», «Konfidenz-Update faellig».

## Explizit

Ausloesen bei: «profil anzeigen», «profil aktualisieren», «profil anlegen», «beziehungs-stand», «firma nachfuehren», «branchen-notizen», «pflege-audit».

## Datei erstellen

Auslosen, wenn `<account>/recherche/personen/<vorname-nachname>.md` (bzw. `firmen/<firma>.md`, `branchen/<branche>.md`) nicht vorhanden ist UND substanzielle Hypothesen oder Material vorliegen:

1. Stamm-Template uebernehmen (Pflicht-Sektionen siehe `references/output-strukturen.md`).
2. Profilhypothesen mit Konfidenz und Beleg eintragen.
3. Begegnungs-Log mit Erst-Eintrag fuellen (Datum, Sub-Modus, Mandat/Anlass, Quelle).
4. `# INTERN — Nicht fuer externe Weitergabe`-Header setzen.

## Triggert nicht bei

- **Eigene Substanz der eigenen Person/Firma** — gehoert zu `polly-positioning` (`POSITIONING-<user>.md`, `PROFIL-<user>.md`, `PERSONA-<user>.md`).
- **Sitzungs-Sentiment ohne Akkumulations-Auftrag** — gehoert zu `tristan-transcript` (`INTERN-SENTIMENT-...md`).
- **Mandats-spezifische Recherche**, die nicht in Personen-/Firmen-/Branchen-Profile gehoert — gehoert in `<mandat>/recherche/` oder `<mandat>/angebot/`.
- **FAKTEN.md-Schema-Aenderungen** — `oskar-organiser` ist Konventions-Owner; third-party-research schreibt nur Eintraege nach diesem Schema.

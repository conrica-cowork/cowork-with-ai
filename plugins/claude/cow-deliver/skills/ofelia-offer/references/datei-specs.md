---
name: proposal-creation-datei-specs
date: 2026-06-05
content_digest: sha256:b728878880149f7222e71b9426a0cee0fcc2fd82c0560228b464ec5f4e86e062
---

# proposal-creation — Datei-Spezifikationen

Vier Angebotsdateien, alle im Verzeichnis `angebot/`. Reihenfolge ist verbindlich: ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL. Keine Datei beginnen, solange ihre Abhaengigkeit nicht mindestens als Entwurf vorliegt.

## Uebersicht und Abhaengigkeiten

| Datei | Inhalt | Abhaengigkeit |
|---|---|---|
| `ANGEBOT-ANFRAGE.md` | Ausgangslage, Ziele, Ergebnisse, Erfolgsfaktoren, Rahmenbedingungen, Termine, Auftraggeber | Quelle: ANGEBOTSGRUNDLAGE oder INTERN-DISCOVERY-AUSWERTUNG |
| `ANGEBOT-KONZEPT.md` | Inhaltliches Konzept: Ablauf, Methoden, Materialien | Abhaengig von: ANGEBOT-ANFRAGE.md + Fach-Skill |
| `ANGEBOT-VORGEHEN.md` | Vorgehen ab Auftragserteilung: Projektphasen, Meilensteine, Zusammenarbeit | Abhaengig von: ANGEBOT-ANFRAGE.md |
| `ANGEBOT-KOMMERZIELL.md` | Aufwandschaetzung, Konditionen, Preise, Zahlungsbedingungen | Abhaengig von: ANGEBOT-KONZEPT.md + ANGEBOT-VORGEHEN.md |

## ANGEBOT-ANFRAGE.md

Quelle: `tristan-transcript` mit Thema Discovery (ANGEBOTSGRUNDLAGE oder INTERN-DISCOVERY-AUSWERTUNG) oder direkte Angaben vom User.

Pflichtfelder:

1. **Auftraggeber** – Name, Funktion, Unternehmen, Kontakt
2. **Ausgangslage** – Situation des Kunden, Kontext, Druck, Anlass
3. **Ziele** – Was soll nach dem Mandat anders sein? (3–5, nummeriert)
4. **Ergebnisse** – Greifbare Outputs des Mandats (was liegt am Ende vor?)
5. **Erfolgsfaktoren** – Was muss stimmen, damit es gelingt?
6. **Rahmenbedingungen** – Mandatstyp, Zielgruppe, Format, Dauer, Ort, Budget-Indikation, Signalwirkung
7. **Termine** – Meilensteine mit Datum und Status

Stil: Sachlich, konkret, aus Kundenperspektive formuliert.

- IF ANGEBOTSGRUNDLAGE oder INTERN-DISCOVERY-AUSWERTUNG vorhanden → Inhalte destillieren, nicht kopieren.
- IF Feld nicht geklaert → «Noch offen» markieren, nicht erfinden.

## ANGEBOT-KONZEPT.md

Quelle: ANGEBOT-ANFRAGE.md + aktivierter Fach-Skill (z.B. workshop).

Pflichtfelder:

1. **Leitidee** – Konzeptname oder Metapher (falls vorhanden), Kerngedanke in 2–3 Saetzen
2. **Programmarchitektur** – Gesamtstruktur: welche Teile, welche Reihenfolge, wer ist verantwortlich
3. **Ablauf** – Detaillierter Zeitplan mit Bloecken, Methoden, Outputs, Materialien
4. **Methoden** – Beschreibung der eingesetzten Formate (kurz, mit Eignung fuer Kontext)
5. **Materialien & Vorbereitung** – Was wird benoetigt, was muessen Teilnehmende vorbereiten

- IF Fach-Skill aktiv (z.B. workshop) → Playbook und Methoden-Auswahllogik daraus verwenden.
- IF Ablauf > halber Tag → Energiekurve, Methodenvielfalt und Puffer gemaess Fach-Skill pruefen.

## ANGEBOT-VORGEHEN.md

Beschreibt den Ablauf der Zusammenarbeit ab Auftragserteilung.

Pflichtfelder:

1. **Projektphasen** – Typisch: Vorbereitung → Durchfuehrung → Nachbereitung
2. **Meilensteine & Lieferobjekte** – Was wird wann geliefert?
3. **Zusammenarbeit & Kommunikation** – Ansprechpersonen, Abstimmungsrhythmus, Werkzeuge
4. **Vorbereitungsauftraege** – Was braucht go beyond vom Kunden? Was bereitet go beyond vor?

Stil: Kurz, operativ, ohne Werbung. Der Kunde soll sehen, was passiert – nicht warum es toll ist.

## ANGEBOT-KOMMERZIELL.md

Quelle: ANGEBOT-KONZEPT.md + ANGEBOT-VORGEHEN.md + Vorgaben vom User.

Pflichtfelder:

1. **Leistungsumfang** – Was ist enthalten? (Aufzaehlung)
2. **Aufwandschaetzung** – Tabelle: Leistung | Person | Aufwand | Ansatz | Betrag
3. **Konditionen** – Gueltigkeit, Inkl./Exkl., Reisespesen
4. **Zahlungsbedingungen** – Faelligkeit, Rechnungsstellung

- IF Budget-Indikation vorhanden → Aufwand daran orientieren, nicht blind kalkulieren.
- IF kein Preisansatz genannt → Fragen, nicht schaetzen.
- Preise IMMER vom User bestaetigen lassen. Der Skill schlaegt vor, der User entscheidet.

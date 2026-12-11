---
name: transcript-analysis-vorgehen
date: 2026-05-31
content_digest: sha256:6361fa1aae24144a85a268d3e844567e61af88e1a96f170aeaa9f3f80bff0350
---

# transkript-analyse — Vorgehen

Default-Sequenz und Routing.

## Default-Sequenz

1. Transkript lesen — komplett. Bei mehreren Quellen: alle zuerst lesen, Widersprueche markieren, Chronologie klaeren.
2. `FAKTEN.md` auf Mandatsstufe (gleiche Stufe wie `TASKS.md`) suchen und lesen, falls vorhanden.
3. **Thema** und **Sub-Modus(e)** bestimmen (Routing-Sektionen unten). Mehrere Sub-Modi moeglich.
4. **Pflicht-Outputs** erstellen: Destillation, Sentiment, Profilhypothesen, FAKTEN-Vorschlag, TASKS-Vorschlag (Detail in `pflicht-outputs.md`).
5. **Sub-Modus-spezifische Zusatz-Outputs** erstellen — additiv pro gewaehltem Sub-Modus (Detail in [`ref_thema-sales`](ref_thema-sales.md), [`ref_thema-mandat`](ref_thema-mandat.md), [`ref_thema-beziehungspflege`](ref_thema-beziehungspflege.md)).
6. **FAKTEN-Vorschlag** anzeigen, auf Bestaetigung warten — nie direkt in `FAKTEN.md` schreiben.
7. **TASKS-Vorschlag** anzeigen, auf Bestaetigung warten — nie direkt in `TASKS.md` schreiben.
8. **Profilhypothesen-Uebergabe** an `recherche-dritte` vorschlagen: pro Person ein Block mit Vorschlag fuer `{{ACCOUNT}}/recherche/personen/{{VORNAME_NACHNAME}}.md`.
9. Dateien im passenden Phasenordner ablegen (typisch: `angebot/` bei Sales-Vorvertrag, `vertrag/` bei Vertragsverhandlung, `leistung/` bei Mandat, `recherche/` bei Beziehungspflege).
10. QS via `cowork-review` ausloesen — insbesondere Pruefung gegen `FAKTEN.md` vor externer Verwendung.

## Routing — Thema bestimmen

| Gespraechsart | Thema |
|---|---|
| Sales/Discovery, Auftragsklaerung, Angebotsbesprechung, Vertragsverhandlung | **Sales** |
| Status, Abstimmung, Workshop, Ideation, Eskalation, Retrospektive in laufendem Mandat | **Mandat** |
| Coffee Call, Kennenlernen, Checkup, Empfehlungsgespraech, Networking-Nachgespraech | **Beziehungspflege** |

Wenn unklar → max. eine Frage: "Welches Thema — Sales, Mandat oder Beziehungspflege?"

## Routing — Sub-Modus bestimmen

| Thema | Sub-Modi |
|---|---|
| Sales | `discovery` (Bedarf, Sponsor, Budget); `auftragsklaerung` (Scope-Schaerfung); `angebotspraesentation` (Reaktion, Anpassung); `vertragsverhandlung` (Konditionen, Klauseln) |
| Mandat | `koordination` (Status, Aufgaben — Default); `workshop` (Entscheide, Voting, Gruppendynamik); `ideation` (Ideen, Cluster); `eskalation` (Konflikt, Positionen); `retrospektive` (Lessons Learned) |
| Beziehungspflege | `kennenlernen` (Erstkontakt); `coffee-call` (lockerer Austausch); `checkup` (Stand-Check bestehende Beziehung); `empfehlungsgespraech` (Vermittler im Spiel) |

Wenn unklar → max. eine Frage mit den passenden Sub-Modi des erkannten Themas. Mehrere Sub-Modi koennen aktiviert werden, wenn das Gespraech mehrere Phasen abdeckt (z.B. Workshop mit Ideation-Anteil; Angebotspraesentation mit Vertragsverhandlung).

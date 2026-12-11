---
name: ast_review-report
description: Review-Report-Vorlage — Ergebnis einer Konzept-Prüfung auf drei Ebenen
  (Schritt, Ergebnis, Achsen), je Prüfpunkt mit Status, Begründung, Gegenmassnahme
  und Kritikalität.
locale: de-CH
lifecycle: o1:new
conrica_dev_id: 20260626-063533678-598Tgxf8UES4L
asset_type: other
content_digest: sha256:54bfeb6470dee310c7269242a63e72683d1a6304370b02b019ed8af0eba75f53
---

# Review-Report

## Description

Das Liefer-Artefakt der Prüf-Achse (`prompt_pruefung`): die strukturierte Beurteilung eines
Konzepts — eigenes oder fremdes. Drei Ebenen (Schritt · Ergebnis · Achsen), je Prüfpunkt mit
Status, Begründung, Gegenmassnahme und Kritikalität. Die Kritikalität skaliert mit den Achsen
(grösser / länger / beschlussorientierter → höheres Risiko).

## Usage

Pro Prüfpunkt eine Zeile; Status mit ✅ erfüllt / ⚠️ teilweise / ❌ nicht erfüllt / ➖ n/a.
Erst die drei Ebenen durchgehen, dann ein Gesamturteil mit den Top-Massnahmen. `{{Platzhalter}}`
ersetzen. Kriterien aus [`ref_review`](../references/ref_review.md) / [`ref_antipatterns`](../references/ref_antipatterns.md) / [`ref_skalierungsachsen`](../references/ref_skalierungsachsen.md).

## Eckdaten

- **Geprüftes Konzept:** {{Titel}} · **Typ:** {{…}} · **Datum Review:** {{…}}
- **Achsen-Kurzprofil:** Teilnehmer {{…}} · Netto-Zeit {{…}} · Verbindlichkeit {{Stimmungsbild→Beschluss}}

## Ebene 1 — Schritt (ist jeder Erarbeitungs-Schritt vollständig?)

| Prüfpunkt | Status | Begründung | Gegenmassnahme | Kritikalität |
|---|---|---|---|---|
| Auftragsklärung vollständig | {{✅/⚠️/❌}} | {{…}} | {{…}} | {{Hoch/Mittel/Tief}} |
| Grobkonzept stimmig (Energiekurve, Pausen) | {{…}} | {{…}} | {{…}} | {{…}} |
| Detailkonzept methodisch sauber | {{…}} | {{…}} | {{…}} | {{…}} |

## Ebene 2 — Ergebnis (hält das fertige Konzept?)

| Prüfpunkt | Status | Begründung | Gegenmassnahme | Kritikalität |
|---|---|---|---|---|
| Jeder Block ein klares Grundmuster | {{…}} | {{…}} | {{…}} | {{…}} |
| Output je Block sichtbar/konkret | {{…}} | {{…}} | {{…}} | {{…}} |
| Pausen / Aktivierung / Energiekurve | {{…}} | {{…}} | {{…}} | {{…}} |
| Bei Training: Lernziel · Anwenden ≥30% · Check · Transfer | {{…}} | {{…}} | {{…}} | {{…}} |

## Ebene 3 — Achsen (sind die Skalierungs-/Design-Achsen kohärent?)

| Prüfpunkt | Status | Begründung | Gegenmassnahme | Kritikalität |
|---|---|---|---|---|
| Achsen-Setzung passt zu Ziel/Verbindlichkeit | {{…}} | {{…}} | {{…}} | {{…}} |
| Format-Passung zur Teilnehmerzahl/Sozialform | {{…}} | {{…}} | {{…}} | {{…}} |

## Gesamturteil

- **Befund:** {{tragfähig / mit Auflagen / überarbeiten}}
- **Top-Massnahmen (priorisiert):** 1) {{…}} 2) {{…}} 3) {{…}}

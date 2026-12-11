---
name: ast_drehbuch
description: Drehbuch-Vorlage — minutengenauer Ablaufplan (Run-of-Show) eines Anlasses,
  je Block mit Grundmuster, Format, Verantwortlichem, Material und Output.
locale: de-CH
lifecycle: o1:new
conrica_dev_id: 20260626-063533678-8c2YHz29qd3z1
asset_type: other
content_digest: sha256:a8974e2d236b13278e60d333be3a35c856a53e583e140d0e957a0c065485d450
---

# Drehbuch — Run-of-Show

## Description

Der minutengenaue Ablaufplan eines Anlasses — die dritte und feinste Granularität nach
Grobkonzept und Detailkonzept. Jede Zeile ist ein Block: Uhrzeit, Dauer, was passiert,
welches **Grundmuster** instanziiert wird, mit welchem **Format**, wer führt, welches
Material nötig ist und welcher **Output** entsteht. Operative Bausteine (Pausen, Verpflegung,
Raumwechsel) stehen als eigene Zeilen.

## Usage

Pro Block eine Zeile ausfüllen; Zeiten rückwärts vom Ende takten und gegen das Zeitfenster
prüfen ([`ref_taktung-rueckwaerts`](../references/ref_taktung-rueckwaerts.md)). Faustregeln: spätestens alle 90 min eine Pause; nach dem
Mittagessen ein aktivierender Block; jeder inhaltliche Block trägt ein klares Grundmuster und
einen sichtbaren Output. `{{Platzhalter}}` ersetzen, nicht zutreffende Zeilen streichen.

## Kopf

- **Anlass / Titel:** {{Titel}}
- **Typ:** {{Workshop / Retraite / Training / Seminar / Tagung}}
- **Datum / Ort:** {{Datum}} · {{Ort}}
- **Teilnehmende:** {{Anzahl}} · {{Kreis}}
- **Ziel / erwartetes Ergebnis:** {{Ergebnistyp + konkretes Ergebnis}}
- **Moderation:** {{Namen / Rollen}}

## Ablauf

| Zeit | Dauer | Block / Inhalt | Grundmuster | Format / Methode | Wer | Material | Output |
|---|---|---|---|---|---|---|---|
| {{09:00}} | {{15′}} | Empfang & Ankommen | Ankommen | {{Check-in}} | {{Mod}} | {{Namensschilder}} | wache Gruppe |
| {{09:15}} | {{20′}} | {{Kontext / Input}} | Informieren | {{Stakeholder-Statement}} | {{AG}} | {{Folien}} | gemeinsame Basis |
| {{09:35}} | {{45′}} | {{Bearbeitung}} | Verarbeiten | {{1-2-4-All}} | {{Mod}} | {{Pinnwand}} | {{Ideen-Cluster}} |
| {{10:20}} | {{15′}} | Pause | — (Pause) | — | — | {{Kaffee}} | — |
| … | … | … | … | … | … | … | … |
| {{16:30}} | {{20′}} | Abschluss & Checkout | Abschliessen | {{AHA-Harvesting}} | {{Mod}} | {{Karten}} | Stimmungsbild |

## Prüfpunkte vor Freigabe

- [ ] Zeiten summiert und gegen das Fenster geprüft (geht das Budget auf?)
- [ ] Mind. alle 90 min eine Pause; nach dem Mittagessen aktivierend
- [ ] Jeder inhaltliche Block trägt Grundmuster · Format · Output · Material
- [ ] Operative Bausteine (Pausen, Verpflegung, Raumwechsel, Ergebnissicherung) eingeplant
- [ ] Bei Training: Anwenden ≥ 30 % der Zeit, Lernerfolgs-Check + Transfer-Auftrag gesetzt

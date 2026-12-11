---
name: ast_protokoll
description: Protokoll-Vorlage — Agenda, Decision-Log (Beschlüsse mit Owner und Termin),
  Action-Items und Parkplatz einer Besprechung.
locale: de-CH
lifecycle: o1:new
conrica_dev_id: 20260626-074454646-7766ejUTDYK3w
asset_type: other
content_digest: sha256:9687da8a9e4ede912968bb28baf3a6321cac433813733691bca1f5cec28b5b78
---

# Protokoll — Besprechung

## Description

Das Liefer-Artefakt einer Entscheidungs-/Working-Session: Agenda mit Ergebnistyp je Traktandum,
das **Decision-Log** (jeder Beschluss mit Owner und Termin), die **Action-Items** und der
**Parkplatz**. Hält fest, was entschieden und vereinbart wurde — nicht jedes gesprochene Wort.

## Usage

Vor dem Termin: Traktanden + erwarteten Ergebnistyp + Pre-Reads eintragen. Im/nach dem Termin:
Beschlüsse ins Decision-Log, Aufgaben in die Action-Items (immer Owner + Termin), Vertagtes auf
den Parkplatz. `{{Platzhalter}}` ersetzen. Beschlüsse sind die Pflicht-Zeilen — ohne Owner und
Termin gilt ein Beschluss als nicht gefasst.

## Kopf

- **Anlass / Titel:** {{Titel}} · **Datum / Dauer:** {{Datum}} · {{Dauer}}
- **Teilnehmende:** {{Namen / Funktionen}} · **Entscheidungsweg:** {{Konsent / Mehrheit / Leitung}}
- **Zweck (erwartetes Ergebnis):** {{Entscheid über … / Erarbeitung von …}}

## Agenda

| # | Traktandum | Ergebnistyp | Zeit |
|---|---|---|---|
| 1 | {{…}} | {{Info / Diskussion / Entscheid}} | {{10′}} |
| 2 | {{…}} | {{…}} | {{…}} |

## Decision-Log (Beschlüsse)

| # | Beschluss | Begründung / Optionen | Owner | Termin |
|---|---|---|---|---|
| B1 | {{Was wurde entschieden}} | {{kurz}} | {{Wer}} | {{Wann}} |

## Action-Items

| # | Aufgabe | Owner | Bis wann | Status |
|---|---|---|---|---|
| A1 | {{Was zu tun ist}} | {{Wer}} | {{Datum}} | offen |

## Parkplatz (vertagt)

- {{Thema}} → {{nächster Termin / anderer Rahmen}}

## Prüfpunkte vor Freigabe

- [ ] Jeder Beschluss hat Owner **und** Termin
- [ ] Genau ein dominanter Zweck bedient (kein meeting-stew)
- [ ] Entscheidungsweg war vorab klar; Beschlüsse sind tragfähig
- [ ] Offene Punkte auf dem Parkplatz, nicht verloren

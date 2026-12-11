---
name: ast_programmplan
description: Programmplan-Vorlage — die Klammer eines mehrteiligen Programms (Themen-/Anlass-Liste,
  Programm-Bogen, Übergänge, Transfer/Zertifizierung).
locale: de-CH
lifecycle: o1:new
conrica_dev_id: 20260626-082224007-17ULRdykxDfP6
asset_type: other
content_digest: sha256:a43167e4835c810c8b6977d33b49fb7de2a69f152a9935a5cb3136348f490a8c
---

# Programmplan

## Description

Die Klammer über einem Programm — die Programm-Ebene über den einzelnen Anlässen. Hält das
Programm-Wirkungsziel, das **Profil** (Reihe/Sammlung), die **Liste der Sub-Anlässe** (je Thema
ein Anlass mit Typ + delegierter Skill), den **Programm-Bogen** (Kick-off → Anlässe → Abschluss),
die **Übergänge** und — bei Reihe — Transfer und Zertifizierung. Das Detail je Anlass entsteht in
der jeweiligen Anlass-Skill (eigenes Drehbuch/Bühnenfahrplan/Protokoll).

## Usage

Profil wählen (Reihe = Zeitachse/Kompetenzaufbau; Sammlung = Tracks/Austausch). Pro distinktem
Thema einen Sub-Anlass eintragen (Typ + Skill). Programm-Bogen takten, Übergänge setzen. Bei Reihe
Transfer-Aufträge zwischen Modulen + Lernerfolg/Zertifizierung ergänzen. `{{Platzhalter}}` ersetzen.

## Kopf

- **Programm / Titel:** {{Titel}} · **Profil:** {{Reihe / Sammlung}}
- **Wirkungsziel (über alle Anlässe):** {{…}}
- **Zielgruppe:** {{…}} · **Dauer / Rhythmus:** {{z.B. 5 Module à 1 Tag über 3 Monate}}
- **Ort / Setting:** {{…}}

## Programm-Bogen

- **Kick-off / Eröffnung:** {{Keynote / Auftakt}}
- **Hauptteil:** die Sub-Anlässe (unten)
- **Abschluss:** {{Synthese / Zertifizierung}}

## Sub-Anlässe (je Thema ein Anlass)

| # | Thema | Anlass-Typ | Skill | Ergebnis | Übergang danach |
|---|---|---|---|---|---|
| 1 | {{…}} | {{Training / Workshop / Talk / Entscheid}} | {{session / talk / meeting}} | {{…}} | {{Transfer-Auftrag / Pause / Track-Wechsel}} |
| 2 | {{…}} | {{…}} | {{…}} | {{…}} | {{…}} |

## Profil-Zusatz

**Reihe (Lehrgang/Weiterbildung):**
- [ ] Lern-Trajektorie über die Module (aufbauende Lernziele)
- [ ] Transfer-Auftrag zwischen je zwei Modulen (70-20-10)
- [ ] Lernerfolgs-Check / Zertifizierung über das Programm

**Sammlung (Konferenz/grosse Klausur/Tagung):**
- [ ] Tracks kuratiert (Call-for-Sessions / Einladung der Beitragenden)
- [ ] Logistik-at-scale (Räume, parallele Slots, Verpflegung, Wegführung)
- [ ] Track-übergreifende Ernte / Doku / Synthese

## Prüfpunkte vor Freigabe

- [ ] Jedes Thema ist ein Sub-Anlass mit eigenem Auftrag (sonst: Block, kein Anlass)
- [ ] Programm-Bogen geschlossen (Kick-off → Anlässe → Abschluss)
- [ ] Übergänge zwischen den Anlässen gesetzt
- [ ] Zeitbudget über alle Anlässe summiert und tragfähig

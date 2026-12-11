---
name: ref_tasks-md-format
conrica_dev_id: 20260622-193214633-Cq88i9VS5T4gb
purpose: TASKS.md-Format — Status-Modell, Format-Regeln (KURZ/LANG) und das kanonische
  Skelett.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:559d3a3c3df231836b1ef93557801b517db7855dbfb5b38e5f565e16c25e2a8f
---


# project-tracking — TASKS.md-Format

Das Schema des TASKS.md-Dokuments: Status-Werte, Format-Regeln und das kanonische Skelett.

## Status-Modell


Status-Werte und Zustaendigkeits-Konvention fuer Elemente in `TASKS.md`. Obsidian-kompatible Checkboxsyntax — funktioniert in Markdown-Viewern, Obsidian und Editoren.

## Checkboxsyntax

| Marker | Bedeutung |
|---|---|
| `[ ]` | Offen |
| `[/]` | In Arbeit |
| `[x]` | Abgeschlossen |
| `[-]` | Zurueckgestellt |
| `[!]` | Blockiert |

## Zustaendigkeit

- Konvention: `@Thomas` | `@Claude` | `@<Beliebiger Name>`
- `@Claude` als Zustaendiger: Task wird beim naechsten Aufruf ausgefuehrt (siehe [`ref_vorgehen`](ref_vorgehen.md)).

## Prioritaet (optional, nur bei Tasks)

`Hoch` | `Mittel` | `Tief`. Wird inline am Task gefuehrt, nicht in einer eigenen Spalte.

## Format-Regeln


Formatwahl richtet sich nach Detailtiefe des Projekts. Eine `TASKS.md` ist intern konsistent — Format pro Element wird einmal gewaehlt und nicht gemischt.

## KURZ vs. LANG

- **KURZ (Tabelle):** Elemente sind knapp benennbar, kein Beschreibungsbedarf.
- **LANG (Abschnitt):** Elemente brauchen Beschreibung, Kontext oder Unterstruktur.

| Element | KURZ → Tabelle | LANG → Abschnitt + Attributblock |
|---|---|---|
| Ziele | Tabellenzeile | Abschnitt mit Freitext |
| Resultate | Tabellenzeile | Abschnitt mit Freitext |
| Meilensteine | Tabelle (immer) | Tabelle (immer) |
| Teilbereiche | Tabellenzeile | Abschnitt mit Freitext + Unterelemente |
| Arbeitspakete | Tabellenzeile | Abschnitt mit Freitext |
| Tasks | Checkbox-Liste (immer) | Checkbox-Liste (immer) |

## Einheitliche Tabellen-Spalten

```
| # | Bezeichnung | Zustaendig | Termin | Status | Ref |
```

## Abschnitt-Attributblock (nach H3-Heading)

```
Zustaendig: @Name | Termin: JJJJ-MM-TT | Status: [ ] | Ref: [#]
[Freitext]
```

## Format-Frage bei Neuanlage

IF `TASKS.md` neu erstellen → einmalige Frage stellen:

> «Kurz (Tabellen) oder Lang (Abschnitte mit Beschreibungen)?»

Antwort gilt fuer alle optionalen Elemente. Meilensteine und Tasks haben festes Format.

## Kanonisches TASKS.md-Skelett


Vorlage, die `vorhabensteuerung` beim Erstellen einer neuen `TASKS.md` verwendet. Optionale Sektionen weglassen, wenn nicht relevant. Format (KURZ/LANG) gemaess Antwort auf die Format-Frage waehlen (siehe Abschnitt *Format-Regeln* oben).

## Skelett

```markdown
---
Projekt: [Name]
Format: [Kurz | Lang]
Status: Aktiv
Verantwortlich: [Name]
Start: JJJJ-MM-TT
Ende: JJJJ-MM-TT
---

# [Projektname]

[Freitext: Hintergrund, Kontext, Links zu relevanten Dokumenten]

---

### Ziele *(optional)*

FORMAT KURZ:
| # | Bezeichnung | Zustaendig | Termin | Status | Ref |
|---|---|---|---|---|---|
| Z-1 | [Ziel] | @Thomas | JJJJ-MM-TT | [ ] | |

FORMAT LANG:
#### Z-1: [Ziel]
Zustaendig: @Thomas | Termin: JJJJ-MM-TT | Status: [ ]
[Freitext]

### Resultate *(optional)*

FORMAT KURZ:
| # | Bezeichnung | Zustaendig | Termin | Status | Ref |
|---|---|---|---|---|---|
| R-1 | [Resultat] | @Thomas | JJJJ-MM-TT | [ ] | Z-1 |

FORMAT LANG:
#### R-1: [Resultat]
Zustaendig: @Thomas | Termin: JJJJ-MM-TT | Status: [ ] | Ref: Z-1
[Freitext]

### Meilensteine *(optional)*

| # | Bezeichnung | Termin | Status | Ref |
|---|---|---|---|---|
| M-1 | [Meilenstein] | JJJJ-MM-TT | [ ] | |

### Teilbereiche *(optional)*

FORMAT KURZ:
| # | Bezeichnung | Zustaendig | Status |
|---|---|---|---|
| TB-1 | [Name] | @Thomas | [ ] |

FORMAT LANG:
#### TB-1: [Name]
Zustaendig: @Thomas | Status: [ ]
[Freitext, Beschreibung]

### Arbeitspakete *(optional)*

FORMAT KURZ:
| # | Bezeichnung | Zustaendig | Termin | Status | Ref |
|---|---|---|---|---|---|
| AP-1 | [Name] | @Thomas | JJJJ-MM-TT | [ ] | TB-1 |

FORMAT LANG:
#### AP-1: [Name]
Zustaendig: @Thomas | Termin: JJJJ-MM-TT | Status: [ ] | Ref: TB-1
[Freitext, Beschreibung]

### Tasks *(Pflicht)*

- [ ] [Task] | @Thomas | JJJJ-MM-TT | Prio: Hoch | Ref: AP-1
- [/] [Task in Arbeit] | @Claude
- [x] [Abgeschlossener Task] | @Thomas | JJJJ-MM-TT
- [!] [Blockierter Task] | Abhaengig von: AP-1
- [-] [Zurueckgestellter Task]

### Entscheide

| Datum | Entscheid | Durch |
|---|---|---|
| JJJJ-MM-TT | [Beschreibung] | [Name] |
```

## Datei-Eigenschaften

- Datei: `TASKS.md`.
- Ort: Mandats-Ordner-Root (gleiche Ebene wie `FAKTEN.md`).
- Optimiert fuer Mensch (lesbar, navigierbar, Freitext erlaubt).
- Freitext: niemals ueberschreiben oder loeschen.
- YAML-Frontmatter: bei Status- oder Datumsaenderung aktualisieren.

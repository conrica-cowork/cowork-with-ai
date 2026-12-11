---
name: transcript-analysis-output-strukturen
date: 2026-05-31
content_digest: sha256:0510c2ab68a5d45cedc136891e4dfadec13fedbd45a89d1e1b53d1dfd82bd20d
---

# transkript-analyse — Output-Strukturen

Dateinamen sind Owner-Domaene von `ablage`. transkript-analyse definiert keine eigene Filename-Konvention, sondern verwendet die jeweils aktuelle Filing-Konvention aus `ablage`.

## Naming-Regeln

- **Liefer-Dokumente** (extern-tauglich, gehen an Kunde): Dateinamen nach `ablage`-Konvention mit Account/Mandats-Praefix, z.B. `gb.[account].[thema].[JJJJMMTT].[ext]`.
- **Interne Analyse-Outputs**: kein Account-Praefix; lowercase, Bindestriche, Datum als Suffix direkt vor der Extension; `intern-` als Kennzeichnung verwenden, wo der Inhalt nicht extern teilbar ist.
- **Anti-Pattern**: Datum-Praefix oder GROSSBUCHSTABEN in Dateinamen — verstoesst gegen `ablage`-Konvention.

Interne Dateien tragen im Filename eine lowercase-`intern-`-Kennzeichnung als Teil des Stichworts sowie den Header `# INTERN — Nicht fuer externe Weitergabe` (doppelte Sicherung).

## Pflicht-Outputs (immer, fuer jedes Thema, jeden Sub-Modus)

| Output | Naming durch `ablage` | Sichtbarkeit |
|---|---|---|
| Fachliche Destillation | Liefer-Dokument, falls extern geteilt: `ablage`-Deliverable-Naming mit `gb.[account]...`; sonst interner Analyse-Output mit Datums-Suffix | extern |
| Sentiment-Analyse | interner Analyse-Output nach `ablage`-Konvention; `intern-sentiment` als Stichwort | intern |
| Profilhypothesen je Person | interner Analyse-Output nach `ablage`-Konvention; `intern-profilhypothesen` als Stichwort | intern |
| FAKTEN-Vorschlag | interner Vorschlags-Output nach `ablage`-Konvention; `fakten-vorschlag` als Stichwort | Vorschlag, ablage konsumiert |
| TASKS-Vorschlag | (inline, nicht als File) | Vorschlag, auf Bestaetigung warten |

## Themen-spezifische Zusatz-Outputs

### Thema Sales

| Sub-Modus | Zusatz-Outputs | Naming durch `ablage` |
|---|---|---|
| Discovery | Discovery-Auswertung, Politische Landkarte, Angebotsgrundlage, Kaufbereitschaft | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-`, Angebotsgrundlage als Liefer-/Uebergabe-Dokument je nach Verwendung |
| Auftragsklaerung | Scope-Snapshot, aktualisierte Angebotsgrundlage, Klaerungs-Delta | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-`, Angebotsgrundlage als Liefer-/Uebergabe-Dokument je nach Verwendung |
| Angebotspraesentation | Reaktions-Matrix, Anpassungs-Auftrag, Konkurrenz-Hinweise, Entscheid-Naehe | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-`, Anpassungs-Auftrag als Uebergabe an `angebotserstellung` |
| Vertragsverhandlung | Konditionen-Matrix, Zugestaendnisse-Logbuch, Vertragsklauseln-Befund, Verhandlungs-Stand | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |

### Thema Mandat

| Sub-Modus | Zusatz-Outputs | Naming durch `ablage` |
|---|---|---|
| Koordination | Mandatsanalyse | Dateinamen nach `ablage`-Konvention; intern, wenn Einschaetzungen enthalten sind |
| Workshop | Entscheide & Divergenzen, Voting/Priorisierung, Gruppendynamik, Open-Loops | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |
| Ideation | Ideen-Inventar, Cluster, Konvergenz/Divergenz | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |
| Eskalation | Positionen/Interessen, Loesungsraeume, Beziehungs-Risiken | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |
| Retrospektive | Staerken/Schwaechen, Lessons Learned, Muster | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |

### Thema Beziehungspflege

| Sub-Modus | Zusatz-Outputs | Naming durch `ablage` |
|---|---|---|
| Kennenlernen | Beziehungs-Stand, Anknuepfungspunkte, Latentes Potenzial, Netzwerk-Map, Follow-up-Empfehlung | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |
| Coffee Call | dito (gleiches Raster, anderer Gespraechstyp) | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |
| Checkup | Beziehungs-Drift, Veraenderungen seit letztem Kontakt, Anknuepfung, Follow-up | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |
| Empfehlungsgespraech | Tuer-Oeffner-Logik, Empfehlungs-Hintergrund, Netzwerk-Bruecken, Follow-up | Dateinamen nach `ablage`-Konvention; interne Outputs mit `intern-` |

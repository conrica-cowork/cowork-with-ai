---
name: transcript-analysis-schnittstellen
date: 2026-05-31
content_digest: sha256:80e8dbf4a9755f9cfc3550327d3097d54c359f394366af63bd0fdac8a6ce660f
---

# transkript-analyse — Schnittstellen

Outgoing edges only. transkript-analyse konsumiert nachgelagerte Skills; sie kennen den Aufrufer nicht (`spec_skill-dev`).

## Nachgelagerte Skills

| Skill | Beziehung |
|---|---|
| `ablage` | Provider der Filing-Naming-Konvention und der Mandats-/Phasenstruktur. transkript-analyse konsumiert diese Konvention fuer alle Dateinamen, statt eigene Filename-Patterns festzuschreiben. `ablage` ist Konventions-Owner von `FAKTEN.md` (Schema in `ablage/references/REFERENCE.md`); transkript-analyse ist Inhalts-Lieferant fuer Eigennamen und Termine (siehe Abschnitt *Schreibrolle in FAKTEN.md*). Profilhypothesen-Sitzungs-Files werden im Mandatsordner abgelegt; akkumulierte Personen-Profile gehoeren in `{{ACCOUNT}}/recherche/personen/{{VORNAME_NACHNAME}}.md`. |
| `recherche-dritte` | Owner der akkumulierten Personen-, Firmen- und Branchen-Profile in `{{ACCOUNT}}/recherche/`. transkript-analyse uebergibt pro Person einen Hypothesen-Vorschlag mit Beleg und Konfidenz. recherche-dritte entscheidet ueber Aufnahme, Mergen, Verfeinerung. |
| `cowork-review` | Pflicht-QS nach jeder Analyse, insbesondere fuer Eigennamen-Verifikation gegen `FAKTEN.md` vor externer Verwendung. |
| `angebotserstellung` | Empfaenger der Angebotsgrundlage (Sales-Sub-Modi Discovery, Auftragsklaerung) und des Anpassungs-Auftrags (Sales-Sub-Modus Angebotspraesentation). Dateinamen folgen `ablage`. transkript-analyse macht selbst keine Angebote. |
| Connector (`storage_*`) | Pflichtweg fuer alle Schreibvorgaenge in SharePoint/OneDrive: `storage_write` → `storage_confirm` (STOP-Gate). |

## Schreibrolle in FAKTEN.md

Extrahiert aus Gespraechen:

- **Eigennamen** (Personen, Firmen, Orte) → Kategorie *Eigennamen*.
- **Termine** (Workshop-, Keynote-, Meilenstein-Termine) → Kategorie *Termine*.

Neue Eintraege zunaechst mit Status `neu-vorgeschlagen`. Nach Bestaetigung durch Thomas auf `verifiziert`. Bei Unsicherheit `unklar`. Schema und Status-Werte siehe `ablage/references/REFERENCE.md` (Abschnitt *FAKTEN.md — Schema*). Schreibvorgang laeuft mechanisch ueber die Connector-Storage-Tools (`storage_write` → `storage_confirm`). Bei aehnlichen oder mehrdeutigen Eintraegen `kollisionsgefahr` setzen, nicht automatisch zusammenfuehren.

---
name: proposal-creation-fakten-pflichtquelle
date: 2026-06-05
content_digest: sha256:4f86e6bc5068014153d9b1369eca9b469294601a2c6f333a6acc6ad0985ce336
---

# proposal-creation — FAKTEN.md als Pflichtquelle

Beim Start des Angebotsprozesses muss `FAKTEN.md` im Arbeitsordner auf gleicher Stufe wie `TASKS.md` vorhanden sein.

## IF FAKTEN.md fehlt

1. Datei anlegen mit Skelett (Skelett-Owner: `oskar-organiser`).
2. Aus vorhandenen Quellen erste Eintraege vorschlagen:
   - `ANGEBOTSGRUNDLAGE`
   - `INTERN-DISCOVERY-AUSWERTUNG`
   - Transkripte und `FAKTEN.md`-Vorschlaege
   - Mails / Briefings / Kundendokumente
   - bestehende Angebotsdateien
3. Unklare Eintraege als `unklar`, `kollisionsgefahr` oder `user-entscheid noetig` markieren.
4. Um Bestaetigung bitten, bevor unklare Entitaeten in Kundendokumente uebernommen werden.

## IF FAKTEN.md vorhanden

1. Datei vor jedem Angebotsdokument lesen.
2. Alle Personen, Firmen, Projekte/Mandate, Produkte/Brands, Orte und Daten aus dem Angebotsentwurf dagegen pruefen.
3. Neue oder unklare Eintraege als Ergaenzungsvorschlag ausgeben.

## Schema — Single Source of Truth

Schema, Pflichttabellen-Struktur, Status-Werte und harte Regeln von `FAKTEN.md` sind beim `oskar-organiser`-Skill dokumentiert (Contract `filing-fakten-skeleton`). `oskar-organiser` ist Konventions-Owner. `ofelia-offer` konsumiert das Schema, dupliziert es nicht.

## Pruefpflicht vor Kundendokumenten

Kein kundennahes Angebotsdokument gilt als pruefbereit, solange relevante Personen, Organisationen, Produkte/Brands, Orte oder Termine darin nicht in `FAKTEN.md` gefuehrt oder als offen markiert sind.

Vor jedem `ANGEBOT-*.md` pruefen:

- Auftraggeber: Name, Funktion, Unternehmen, Kontakt korrekt?
- Firmen-/Organisationsnamen offiziell und konsistent?
- Projekt-/Mandatsnamen konsistent?
- Produkte und Brands getrennt und korrekt bezeichnet?
- Orte praezise genug: Bezeichnung, Adresse, Gebaeude/Trakt, Raum/Sitzungszimmer, Zusatzinfo?
- Termine und Daten geprueft?
- Keine unklaren Entitaeten stillschweigend bereinigt?

## Schreibrolle in FAKTEN.md

`ofelia-offer` liefert Eintraege in den Kategorien **Lieferobjekte**, **Mengen** und **Preise**:

- Nach Angebotsfreigabe: Eintraege mit Status `offeriert`.
- Nach Auftragserteilung: Status auf `vereinbart` setzen.

Schema und Status-Werte gehoeren `oskar-organiser` (Contract `filing-fakten-skeleton`). Schreibvorgang laeuft mechanisch ueber die Connector-Storage-Tools `storage_write` → `storage_confirm` (kein direkter Graph-PUT). Bestehende Eintraege nicht ueberschreiben — bei Abweichungen `kollisionsgefahr` markieren.

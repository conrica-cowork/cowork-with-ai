---
name: ref_aktivierung
conrica_dev_id: 20260622-193214634-B8AH9S5JUxfeh
purpose: Trigger und Always-Active-Verhalten des project-tracking-Skills.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:514c1b2c6fe874f6f458867d72f4d2ab8f614f00344309c749a23f29fbc84c57
---


# vorhabensteuerung — Aktivierung

Wann der Skill triggert. Quelle fuer Description-Trigger-Liste und Konflikt-Abgrenzung.

## Automatisch

`TASKS.md` aktualisieren, wenn:

- ein neuer Task, ein Arbeitspaket oder ein Meilenstein definiert wird;
- ein Status sich aendert (abgeschlossen, blockiert, zurueckgestellt);
- eine Entscheidung getroffen wird (geht in die Entscheide-Tabelle);
- `@Claude` als Zustaendiger eingetragen ist — Task beim naechsten Aufruf ausfuehren.

## Explizit

Auslosen bei: «tasks aktualisieren», «projekt updaten», «status setzen», «neuer task».

## Datei erstellen

Auslosen, wenn `TASKS.md` nicht vorhanden ist UND das Projekt mehr als drei Tasks hat:

1. Template uebernehmen (Skelett in [`ref_tasks-md-format`](ref_tasks-md-format.md)).
2. Begriffe klaeren (siehe [`ref_vorgehen`](ref_vorgehen.md)).
3. Format klaeren (Format-Regeln in [`ref_tasks-md-format`](ref_tasks-md-format.md)).
4. Datei anlegen.

## Triggert nicht bei

- Session-Wissen oder Notizen (gehoert zu `session-persistenz`).
- Langzeit-Archivierung von Projekten.
- Kundennahe Lieferdokumente (gehoeren zu `angebotserstellung`, `content-erstellung` etc.).

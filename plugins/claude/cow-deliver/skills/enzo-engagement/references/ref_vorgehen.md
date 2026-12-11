---
name: ref_vorgehen
conrica_dev_id: 20260622-193214634-DoWEXJsG42SRP
purpose: Vorgehen bei der TASKS.md-Pflege — UPDATE, CREATE, @Claude-Tasks und die
  Schreibrolle in FAKTEN.md.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:1fc8beb185953197fef963ef5db2bb6ae23a93bf733052372dc67ae40506ec83
---


# project-tracking — Vorgehen

Drei Modi: UPDATE einer bestehenden `TASKS.md`, CREATE einer neuen `TASKS.md`, Ausfuehrung von Tasks, die `@Claude` zugewiesen sind. Plus die Schreibrolle in `FAKTEN.md`, die UPDATE- und CREATE-Modus begleitet.

## UPDATE (bestehende Datei)

1. `TASKS.md` lesen.
2. Betroffene Zeile(n) anpassen (Status, Datum, Zustaendigkeit).
3. Neue Tasks am Ende der Tasks-Sektion einfuegen.
4. Entscheide in die Entscheide-Tabelle ergaenzen.
5. YAML `Status`/`Ende` aktualisieren, wenn Projekt abgeschlossen.
6. Datei speichern.

## CREATE (neue Datei)

1. Begriffe klaeren (aus Kontext oder eine Frage: bevorzugte Bezeichnungen).
2. Format klaeren (eine Frage: «Kurz (Tabellen) oder Lang (Abschnitte)?»). Siehe Format-Regeln in [`ref_tasks-md-format`](ref_tasks-md-format.md).
3. Template uebernehmen, Format und optionale Sektionen anpassen. Siehe Skelett in [`ref_tasks-md-format`](ref_tasks-md-format.md).
4. Bekannte Inhalte eintragen.
5. Datei speichern.

## @Claude-Tasks

1. Tasks mit `Zustaendig: @Claude` beim Start der Session identifizieren.
2. Status auf `[/]` setzen.
3. Task ausfuehren.
4. IF Task produziert **Kundendokument** (`ANGEBOT-*.md`, `ANGEBOTSGRUNDLAGE-*.md`, Publikationstext)
   → `anti-ai` laden und Self-Check vor dem Speichern durchlaufen.
   IF Task produziert **internes Dokument** (`TASKS.md`, Notizen)
   → `anti-ai` NICHT anwenden.
5. Status auf `[x]` setzen, Erledigungsdatum eintragen.

## Schreibrolle in FAKTEN.md

`vorhabensteuerung` spiegelt aus `TASKS.md` jene Meilensteine in `FAKTEN.md`, die auch auf Kundenebene relevant sind (z.B. Projektstart, Workshop-Termine, Projektende). Schreibt ausserdem in Kategorie **Status** den Stand des Mandats und der Lieferobjekte (`angefragt` | `offeriert` | `vereinbart` | `geliefert`).

- Schema und Status-Werte siehe `ablage/references/REFERENCE.md` (Abschnitt *FAKTEN.md — Schema*). `ablage` ist Konventions-Owner; `vorhabensteuerung` konsumiert das Schema, dupliziert es nicht.
- Schreibvorgang laeuft mechanisch ueber die Connector-Storage-Tools (`storage_write` → `storage_confirm`; kein direkter Graph-PUT).
- Doppeleintraege vermeiden — bei Terminaenderung in `TASKS.md` den `FAKTEN.md`-Eintrag mit aktualisieren.
- Bei Konflikten oder aehnlichen Eintraegen `kollisionsgefahr` oder `user-entscheid noetig` setzen, nicht automatisch zusammenfuehren.

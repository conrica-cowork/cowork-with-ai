---
name: tasks
id: 0f5d1c3a-7e6b-4a92-9c84-2b1d5e8f3a07
version: 0.0.0
description: Das TASKS.md-Vorhaben-Tracking-Dokument — menschen-optimiert, Freitext-tolerant.
  Owner project-tracking; Termine/Status werden nach FAKTEN.md gespiegelt.
locale: de-CH
lifecycle: o1:new
spec:
  inputs:
  - name: mandat
    type: string
    required: true
    description: Mandat/Kunde, auf den sich das TASKS.md bezieht (Titel-Zeile).
  - name: letzte_aktualisierung
    type: string
    required: true
    description: Datum der letzten Änderung (YYYY-MM-TT).
  outputs:
  - name: offen
    type: list
    required: true
    description: Offene Aufgaben — je Eintrag Aufgabe, Status, Termin, optionale Notiz
      (Freitext-Zone).
    item_shape:
    - name: aufgabe
      type: string
      required: true
      description: Aufgabenbeschreibung.
    - name: status
      type: enum
      required: true
      values:
      - offen
      - in Arbeit
      - blockiert
      - erledigt
      description: Aufgaben-Status.
    - name: termin
      type: string
      required: false
      description: Termin (YYYY-MM-TT, ISO 8601) oder — wenn unbekannt.
    - name: notiz
      type: string
      required: false
      description: Freitext-Notiz pro Aufgabe — nie destruktiv überschrieben.
  - name: erledigt
    type: list
    required: false
    description: Erledigte Aufgaben mit Abschluss-Datum.
  - name: notizen
    type: string
    required: false
    description: Freitext-Zone — wird gelesen, aber nie destruktiv überschrieben.
  gold_standards:
  - id: GS-1
    description: TASKS.md ist menschen-optimiert — Freitext (Notizen-Sektion, Notiz-Felder)
      nie destruktiv überschreiben, nur additiv oder auf expliziten User-Wunsch.
  - id: GS-2
    description: Jede Aufgabe hat Status und (wenn bekannt) Termin; Status nie raten,
      bei Unklarheit User fragen.
  - id: GS-3
    description: FAKTEN.md-Schema gehört filing — nur Termine/Status spiegeln (kein
      Freitext), Schema konsumieren statt erfinden.
content_digest: sha256:b0f5f22fefe1a493b60bdaad7af254c58b0280bb8d52c40f21d1969794547aab
---

# Contract: tasks

Das **TASKS.md**-Dokument — das menschen-optimierte Arbeitsdokument für
pragmatisches Vorhaben-Tracking im Mandats-Kontext. Owner: `project-tracking`.
Freitext-tolerant; die `## Notizen`-Sektion und die `Notiz:`-Felder werden
gelesen, aber **nie destruktiv überschrieben**.

Drei Sektionen — Offen / Erledigt / Notizen. Status-Werte: `offen`, `in Arbeit`,
`blockiert`, `erledigt`. Termin-Format `YYYY-MM-TT` (ISO 8601). Termine und
Status (kein Freitext) werden nach `FAKTEN.md` gespiegelt, dessen Schema
`filing` besitzt (Contract `filing-fakten-skeleton`). Detail im BoK
`tasks-md-format.md`.

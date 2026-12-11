---
name: ref_anti-patterns
conrica_dev_id: 20260622-193214634-6NBEQZRgxgfKo
purpose: Failure-Modes der TASKS.md-Pflege — Spiegelbild der Gold-Standards.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:03988c9669b4b4c28038647cd52a6f559ca131cd45b20f9946f10e26f0d25a7d
---


# project-tracking — Anti-Patterns

Failure-Modes, die eine `TASKS.md`-Pflege ungültig machen. Spiegelbild der
Gold-Standards.

## Failure-Modes

- **Freitext überschreiben oder löschen.** `TASKS.md` ist menschen-optimiert;
  Notizen und Kommentare bleiben erhalten.
- **Begriffe innerhalb einer `TASKS.md` mischen.** Eine Begriffsmenge pro Datei
  (siehe Begriffswahl unten).
- **KURZ- und LANG-Format gemischt einsetzen.** Format wird je optionalem
  Element einmal gewählt.
- **Kundenrelevante Termine in `TASKS.md` ohne Spiegelung in `FAKTEN.md`
  führen.** Termine und Status werden gespiegelt, nicht nur lokal gehalten.
- **`anti-ai` auf interne Dokumente anwenden.** Der Filter gilt nur für
  Kundendokumente.
- **Fremde Owner-Files (FAKTEN-Schema) lokal duplizieren.** Das `FAKTEN.md`-Schema
  gehört `oskar-organiser`; gespiegelt wird write-back, nicht kopiert.

## Begriffswahl (Hintergrund zum zweiten Failure-Mode)

`TASKS.md` arbeitet mit einer kleinen, festen Begriffsmenge. Jeder kanonische
Begriff hat mandatsspezifische Implementierungen, die je nach Kundensprache
übernommen werden.

| Kanonischer Begriff | Mögliche Implementierung je Kontext |
|---|---|
| Meilenstein | Meilenstein · Termin · Datum |
| Teilbereich | Workstream · Phase · Thema · Aufgabenbereich |
| Arbeitspaket | Arbeitspaket · Themenblock · Cluster |
| Task | Task · Aufgabe · To-do |

Bei Neuanlage: bevorzugte Begriffe aus vorhandenen Dokumenten oder Kundensprache
lesen; bei Unklarheit max. eine Rückfrage. Einmal gewählte Begriffe bleiben
innerhalb derselben `TASKS.md` konsistent.

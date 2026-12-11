---
name: ref_schnittstellen
conrica_dev_id: 20260622-193214634-CaiR7NBmygc7K
purpose: Outgoing-Schnittstellen — wen project-tracking konsumiert oder anstösst.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:2e7869f285144f2b9cae3f72c49b1f625eaef317679efa1ae1912303cae7561a
---


# project-tracking — Schnittstellen

Outgoing edges only. `vorhabensteuerung` listet, wen er konsumiert oder anstoesst — nicht, wer ihn aufruft (`spec_skill-dev`).

## Konsumierte Quellen

| Skill | Beziehung |
|---|---|
| `ablage` | Konventions-Owner von `FAKTEN.md` (Schema, Naming, Skelett). `vorhabensteuerung` konsumiert das Schema fuer die Schreibrolle (Termine, Status). |
| `route_engagement` | liefert den Mandats-Kontext beim Session-Start (Kundenordner via `route_filing`/Connector). `TASKS.md` liegt direkt im Mandats-Ordner. |
| `angebotserstellung` | nach Angebotsfreigabe als Trigger: Meilensteine, Lieferobjekte und Termine in `TASKS.md` spiegeln; Status in `FAKTEN.md` mitfuehren. |
| `transkript-analyse` | liefert TASKS-Vorschlaege inline (z.B. neue Tasks aus Gespraechs-Auswertung). `vorhabensteuerung` uebernimmt nach Bestaetigung. |

## Nachgelagerte Skills

| Skill | Beziehung |
|---|---|
| (Quality-Review) | `TASKS.md` wird gegen Festlegungen geprueft (Format-Konventionen, Zustaendigkeits-Logik) — Teil der laufenden Client-Engagement-QS, kein separates Gate/eigene Skill mehr. |
| Connector (`storage_*`) | Pflichtweg fuer jeden SharePoint-Schreibvorgang in `TASKS.md` und `FAKTEN.md`: `storage_write` → `storage_confirm` (STOP-Gate). |

## Bewusste Nicht-Beziehungen

| Skill | Beziehung |
|---|---|
| `session-persistenz` | Trennung: `vorhabensteuerung` pflegt **Vorhaben** (TASKS), nicht **Session-Wissen** (`CLAUDE-MEMORY.md`). |
| `anti-ai` | wird auf `TASKS.md` / interne Notizen **nicht** angewendet (kein Publikationscharakter). Gilt nur fuer @Claude-Tasks, die Kundendokumente produzieren — Detail in [`ref_vorgehen`](ref_vorgehen.md). |

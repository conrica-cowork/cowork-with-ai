---
name: proposal-creation-schnittstellen
date: 2026-06-05
content_digest: sha256:8a8f49860b0986fc80a832e868e39c3c036f524065ed24b7a0faba012e0496b1
---

# proposal-creation — Schnittstellen

Outgoing edges only. `ofelia-offer` listet, wen er konsumiert oder anstoesst — nicht, wer ihn aufruft (`spec_skill-dev`).

## Konsumierte Quellen

| Skill | Beziehung |
|---|---|
| `tristan-transcript` | liefert die Discovery-Destillation (ANGEBOTSGRUNDLAGE bzw. INTERN-DISCOVERY-AUSWERTUNG, Contract `ct_transcript-distillation`) als Quelle fuer `ANGEBOT-ANFRAGE.md`. |
| `oskar-organiser` | Konventions-Owner von `FAKTEN.md` (Schema, Naming, Skelett, Contract `filing-fakten-skeleton`) und der Filing-Dateinamen-Konvention fuer `ANGEBOT-*.md`. |
| `enzo-engagement` | `TASKS.md` (Contract `tasks`) als optionaler Meilenstein-Stand. |
| `workshop`, `stella-strategy` | Fach-Skills fuer `ANGEBOT-KONZEPT.md` — liefern Playbook, Methodenwahl, Energiekurve. Aktivierung je Mandatstyp. Diese Skills pflegen kein Owner-File; die Beziehung ist eine Service-Abhaengigkeit, kein Contract-Edge. |

## Output-Filter

| Skill | Beziehung |
|---|---|
| `anti-ai` | Output-Filter — bei jeder Textproduktion in `ANGEBOT-*.md` aktiv (Self-Check vor Speichern). Service-Abhaengigkeit, kein Contract-Edge. |

## Nachgelagerte Skills

| Skill | Beziehung |
|---|---|
| `enzo-engagement` | `TASKS.md`-Pflege nach Angebotsfreigabe — Meilensteine, Status, kundenrelevante Termine spiegeln. |
| (Quality-Review) | Pflicht-QS vor Auslieferung (Festlegungen + Faktenlage-Konsistenz gegen `FAKTEN.md`) — Teil der laufenden Client-Engagement-QS, kein separates Gate/eigene Skill mehr. |
| Connector (`storage_*`) | Pflichtweg fuer jeden SharePoint-Schreibvorgang (`ANGEBOT-*.md` und `FAKTEN.md`-Eintraege): `storage_write` → `storage_confirm` (STOP-Gate). |

---
name: bmd-schnittstellen
date: 2026-05-31
content_digest: sha256:5010a6d9004027a656207f0596176086833d28156579ecc8977eb840463d0096
---

# bmd — Schnittstellen

Outgoing edges only. `alex-bmd` ist Consumer auf allen Achsen, schreibt aber selber (Stage-1b) noch keinen formalisierten Contract (`spec_skill-dev`).

## Konsumierte Contracts (read-only)

- **`profil`** (Skill, `depends_on_skills`) — `POSITIONING` (Kaeufer-Rolle als WEN fuer Customer-Segment-Anker) und `PROFIL` (Mandats-Historie als Evidenz fuer Wer-bedient-Wen-gut) **read-only**.

- **`persona`** (Modul, via Komposition in `modules-used.yaml`) — PERSONA-Substanz fuer Customer-Segment (Anwendung `PERSONA::bmc-customer-segment`) **read-only** durch BMC-/VPC-/JTBD-Models. Voraussetzung: `modules/persona/` ist gebaut (RFC-PERSONA-REFACTOR Stage-1a-Build steht aus zum Zeitpunkt dieses Manifests — siehe Open Question 1 im Skill).

- **`strategie`** (Stage-2) — Shared Modules `models-blue-ocean-canvas` und `models-porter-activity-system` fuer Wettbewerbs-Differenzierung und Aktivitaets-Kohaerenz. Stage-1b: nicht verfuegbar.

- **`contract-design`** (Stage-2) — formaler Schema-Cut fuer Master-Contract `BUSINESS-MODEL` und Modell-Schemata. Stage-1b: BMC/VPC/JTBD-Outputs bleiben Workspace-Arbeitsdaten ohne formales Schema.

## Kein Master-Contract in Stage-1b

Kein Master-Contract `BUSINESS-MODEL` in Stage-1b — Aggregations-Contract wird in Stage-2 mit `contract-design` gecuttet, wenn der Pilot zeigt, welche Aggregations-Form traegt.

## Skizze des BUSINESS-MODEL-Aggregations-Contracts (Stage-2-Vorbereitung)

Indikative Felder, sobald in Stage-2 gecuttet:

- `mandant`, `flow` (z. B. `startup`), `status` (`in-progress | living | approved`), `flow_stage` (`ideation | research | outline | test | solid`)
- **Modell-Verweise** (read-only auf die Workspace-Instances): `bmc_instance`, `vpc_instance_set`, `jtbd_interview_protocols`
- **Kaeufer-Substrat** (read-only): Verweis auf `persona`-Instanzen mit `application: bmc-customer-segment` (per persona-Modul)
- **Scrutiny-Befunde** pro Stage-Transition (Pass-Log mit Datum, Korrektur-Iterations)
- **Render-Hooks** fuer den BUSINESS-MODEL-Onepager (Stage-2-Render)

Der Cut erfolgt mit `contract-design`, sobald ein Pilot-Mandant durch eine volle Flow-Run gelaufen ist und gezeigt hat, welche Felder load-bearing sind.

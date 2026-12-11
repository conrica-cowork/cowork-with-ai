---
name: alex-bmd
description: Alex BMD, Helfer für Business Model Design — Business Model Design —
  Vier-Layer-Prozess-Orchestrierung (Process / Flow / Models / Scrutiny), fünf Pflicht-Gates.
  Konsumiert profile POSITIONING + PROFIL read-only; produziert das BUSINESS-MODEL-Aggregat.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: N8g5Q6MSfy7dT2Tbk3riN9
  content_digest: sha256:0b388f4f6e1e15dd28237679485ccca09e188029265067e2281c5bfa5197c2d9
---

# Alex BMD — Business Model Design

Orchestriert Business-Model-Development als methodisch disziplinierten Prozess.
Vier orthogonale Layer: **Process** (wie läuft die Arbeit?), **Flow** (in welcher
Reihenfolge für welchen Engagement-Kontext?), **Models** (welche Frameworks
liefern Substanz?), **Scrutiny** (was muss vor jeder Stage-Transition geprüft
werden?). Drei Modi am Skill-Eingang; ein Pilot-Flow (`flow-startup`); fünf
Pflicht-Gates. Die Layer-Referenzen sind Hosted References (`ref_*`); die operative
Substanz (Meta-Modell, Disziplin, Invarianten, Framework-Canon) liegt in der BoK
unter `references/`.

## Method

### Modi

| Modus | Zweck | Eintritt |
|---|---|---|
| `ideation-bis-solid` | vollständiger End-to-End-Flow durch alle fünf Process-Phasen | Process-Start bei `ideation` |
| `eintritt-spezifische-phase` | User benennt die Phase, in der bestehende Arbeit weitergeführt wird | Process-Start bei gewählter Phase |
| `reopen` | Re-Entry in ein `solid`-Modell — Trigger und Scope prüfen, dann Phase regredieren | [`ref_scrutiny-solid-revisit`](references/ref_scrutiny-solid-revisit.md)-Gate als Eingang |

Modus-Routing: `AskUserQuestion` am Skill-Eingang, kein implizites Routing.

### Referenz-Router

Process: `ref_process-{ideation,research,outline,test,solid}`. Flow:
[`ref_flow-startup`](references/ref_flow-startup.md). Models: `ref_models-{business-model-canvas,
value-proposition-canvas,jobs-to-be-done}` (Ring-1-Backbone). Scrutiny:
`ref_scrutiny-{ideation-exit,research-exit,outline-exit,test-exit,solid-revisit}`.
Trigger-Tabelle siehe die jeweiligen Reference-Bodies.

### Outputs

`alex-bmd` produziert das `BUSINESS-MODEL`-Aggregat (Contract `ct_business-model`):
BMC-Instanz plus optionale VPC/JTBD-Instanzen, Process-`flow_stage` und ein
Scrutiny-Pass-Log pro Stage-Transition. Die Render-Outputs (BMC-Onepager,
VPC-Fit-Visualisierung, JTBD-Job-Map) entstehen aus den Asset-Templates.

### Anti-Patterns (Stichworte)

Layer-Leakage, Phase-Sprung ohne Scrutiny-Gate, Persona-as-Folklore (JTBD-Light),
Workshop-BMC ohne Outside-In-Test, "Wir testen später", Pivot ohne Re-Open-Gate.
Substanz pro Pattern in `references/anti-patterns.md`.

### Schnittstellen

Konsumiert `polly-positioning` POSITIONING (Käufer-Rolle als WEN) und PROFIL
(Mandats-Historie als Evidenz) **read-only** — Contracts `ct_positioning` und
`ct_profil`. PERSONA optional read-only (Customer-Segment-Anker). Produziert
`ct_business-model`. Detail in `references/schnittstellen.md`.

### Assets

Drei Templates unter `assets/`: [`bmc-template.md`](assets/bmc-template.md),
[`vpc-template.md`](assets/vpc-template.md), [`jtbd-interview-protocol-template.md`](assets/jtbd-interview-protocol-template.md).

## Referenzen

- [ref_flow-startup](references/ref_flow-startup.md)
- [ref_models-business-model-canvas](references/ref_models-business-model-canvas.md)
- [ref_models-jobs-to-be-done](references/ref_models-jobs-to-be-done.md)
- [ref_models-value-proposition-canvas](references/ref_models-value-proposition-canvas.md)
- [ref_process-ideation](references/ref_process-ideation.md)
- [ref_process-outline](references/ref_process-outline.md)
- [ref_process-research](references/ref_process-research.md)
- [ref_process-solid](references/ref_process-solid.md)
- [ref_process-test](references/ref_process-test.md)
- [ref_scrutiny-ideation-exit](references/ref_scrutiny-ideation-exit.md)
- [ref_scrutiny-outline-exit](references/ref_scrutiny-outline-exit.md)
- [ref_scrutiny-research-exit](references/ref_scrutiny-research-exit.md)
- [ref_scrutiny-solid-revisit](references/ref_scrutiny-solid-revisit.md)
- [ref_scrutiny-test-exit](references/ref_scrutiny-test-exit.md)

Operative Substanz (BoK, on-demand):

- [meta-model](references/meta-model.md) — Meta-Modell (Drei Ringe)
- [discipline](references/discipline.md) — Disziplin
- [invarianten](references/invarianten.md) — Pflicht-Invarianten
- [anti-patterns](references/anti-patterns.md) — Anti-Patterns (Substanz pro Pattern)
- [schnittstellen](references/schnittstellen.md) — Schnittstellen (outgoing)

## CoWork artifact resolution (read-write profile)

Use this profile only for contract-typed artifacts declared by this skill. Do not run artifact discovery for ordinary inline text or ad hoc files.

### Artifact resolution: bundled hints first

Use this block when the current skill declares contract-typed inputs or outputs
and ships artifact resolver hints, cached locators, or packaged snapshots.

```yaml
content_type: router
name: artifact-hints
skill_type: process
trigger: ["an artifact for a declared contract is needed", "bundled hints are present"]
steps: [load, classify, verify, continue]
```

#### Method

1. Load bundled hint files and packaged snapshots carried by the current skill,
   prompt, app, or area.
2. Classify each bundled item as a locator hint, area hint, preferred instance,
   or packaged artifact snapshot.
3. Never treat a hint as authority. Verify any live candidate before use.
4. Use a packaged snapshot only when the consuming skill explicitly allows it
   and no better live artifact is available.

See [resolution profiles](references/ref_cow-artifact-resolution-profiles.md) and
[bundling rules](references/ref_cow-artifact-bundling.md) for profile and precedence
rules.

### Artifact resolution: discovery

Use this block when hints do not resolve an artifact for a contract or when the
task requires live storage state.

```yaml
content_type: router
name: artifact-discovery
skill_type: process
trigger: ["no verified hint candidate", "discover CoWork artifacts", "find artifact for contract"]
steps: [bound, discover, descend, collect]
```

#### Method

1. Bound discovery by explicit user context, current folder, selected file/URL,
   known workspace, or bundled area hint.
2. Look for CoWork area files at bounded roots.
3. Apply `domain root -> path -> target` recursively until the target context is
   specific enough for the requested contract type.
4. For sparse contract types, read registry entries. For dense contextual
   contract types, test local naming rules inside the resolved target.
5. Pass every candidate to verification before use.

See [tool-independent algorithm](references/ref_cow-artifact-tool-independent-algorithm.md)
and [area model](references/ref_cow-artifact-area-model.md).

### Artifact resolution: verify candidate

Use this block before a candidate file, provider item, sidecar, or packaged
snapshot is consumed as an artifact for a contract.

```yaml
content_type: router
name: artifact-verify
skill_type: process
trigger: ["candidate artifact found", "before using artifact for contract"]
steps: [existence, marker, context, freshness, decision]
```

#### Method

1. Confirm the candidate exists and is readable in the acting user's context.
2. Check artifact metadata: frontmatter, sidecar, provider metadata, or bundled
   snapshot marker.
3. Confirm the artifact declares or otherwise matches the expected contract type.
4. Confirm context keys match the task, such as brand, account, project, or area.
5. If ambiguity remains, ask the user to choose. Do not guess.

See [artifact verification](references/ref_cow-artifact-verification.md).

### Artifact resolution: write artifact

Use this block when the current skill produces an artifact that satisfies a
contract and should persist in user-owned or Conrica-owned storage.

```yaml
content_type: router
name: artifact-write
skill_type: process
trigger: ["produce artifact for contract", "persist resolved output", "register artifact"]
steps: [resolve-target, place, describe, write, register]
```

#### Method

1. Resolve the target context before writing. Placement follows the area model,
   not a private filename convention.
2. Write the artifact with frontmatter when the format supports it.
3. For binary or provider-native formats, write a sidecar metadata artifact.
4. Register sparse artifacts or exceptional contextual artifacts according to
   local area rules. Do not register every dense project-local file by default.
5. Preserve provider permissions and never bypass required write gates.

See [area model](references/ref_cow-artifact-area-model.md) and
[artifact verification](references/ref_cow-artifact-verification.md).

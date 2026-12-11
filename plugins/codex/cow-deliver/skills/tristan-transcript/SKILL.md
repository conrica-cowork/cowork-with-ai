---
name: tristan-transcript
description: Tristan Transcript, zuständig für Transkripte — Discovery workhorse —
  Geschäftsgespräch-Transkripte auswerten (drei Themen × Sub-Modi), fünf Pflicht-Outputs
  je Transkript. Konsumiert filing (FAKTEN-Schema); produziert fünf Output-Contracts.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: 7Mw1YNSmJhtQvBxnfHqzuT
  content_digest: sha256:144d564bc3b2e49b2e8ab6e66b5494892d78dd715a106d70d9b462ca3caac84c
---

# Tristan Transcript — Transkripte

Wertet Gesprächstranskripte (VTT, DOCX, TXT) systematisch aus. Drei Themen mit
Sub-Modi — **Sales**, **Mandat**, **Beziehungspflege** (die Hosted References
`ref_thema-*`). Fünf Pflicht-Outputs gelten für jedes Transkript; die operative
Methodik (Russell Circumplex, SPIN/MEDDIC, Riemann-Thomann, DISC) liegt in der
BoK unter `references/`.

## Method

### Inputs

| Input | Owner | Pflicht | Verhalten bei Fehlen |
|---|---|---|---|
| Transkript-Datei (VTT/DOCX/TXT) | User-Upload | Pflicht | nachfragen |
| Thema (Sales/Mandat/Beziehungspflege) | User oder Metadaten | Pflicht | max. eine Klärungsfrage |
| Sub-Modus | User oder Metadaten | Pflicht | max. eine Frage; mehrere möglich |
| `FAKTEN.md` | `oskar-organiser` | optional | weiterarbeiten; Eigennamen als unverifiziert markieren |

### Outputs — fünf Pflicht-Outputs (je ein Contract)

| Output | Sichtbarkeit | Contract |
|---|---|---|
| Fachliche Destillation | extern | `ct_transcript-distillation` |
| Sentiment-Analyse | intern | `ct_transcript-sentiment` |
| Profilhypothesen je Person | intern | `ct_transcript-profile-hypotheses` |
| FAKTEN-Vorschlag | Vorschlag (filing konsumiert) | `ct_transcript-fakten-proposal` |
| TASKS-Vorschlag | inline, auf Bestätigung | `ct_transcript-tasks-proposal` |

Sub-Modus-spezifische Zusatz-Outputs additiv (siehe die `ref_thema-*` Bodies).

### Modi

| Thema | Sub-Modi | Reference |
|---|---|---|
| Sales | discovery, auftragsklärung, angebotspräsentation, vertragsverhandlung | [`ref_thema-sales`](references/ref_thema-sales.md) |
| Mandat | koordination (Default), workshop, ideation, eskalation, retrospektive | [`ref_thema-mandat`](references/ref_thema-mandat.md) |
| Beziehungspflege | kennenlernen, coffee-call, checkup, empfehlungsgespräch | [`ref_thema-beziehungspflege`](references/ref_thema-beziehungspflege.md) |

### Anti-Patterns

Aus einem Gespräch automatisch eine Strategie machen; unklare Eigennamen
glattschreiben; Sentiment ohne Beleg/Konfidenz; Tasks direkt in `TASKS.md`
schreiben; kundenfähige und interne Outputs vermischen.

### Gold-Standards

1. **Transkript-Treue** — Aussagen aus dem Material belegt.
2. **Trennung von Fakt, Hypothese, Empfehlung.**
3. **FAKTEN.md ernst nehmen** — verifizieren oder als offen markieren.
4. **Diskretion** — heikle Personen-/Sentiment-Beobachtungen bleiben intern.

### Schnittstellen

Konsumiert `oskar-organiser` (Naming-Konvention + FAKTEN.md-Schema). Produziert die fünf
Output-Contracts oben; nachgelagert konsumiert von `recherche-dritte`,
`cowork-review`, `angebotserstellung`. Schreibvorgänge laufen über die
Connector-Storage-Tools (`storage_write` → `storage_confirm`). Detail in [schnittstellen](references/schnittstellen.md).

## Referenzen

Themen-Cookbooks (Sub-Modi je Thema):

- [ref_thema-beziehungspflege](references/ref_thema-beziehungspflege.md) — Thema Beziehungspflege
- [ref_thema-mandat](references/ref_thema-mandat.md) — Thema Mandat
- [ref_thema-sales](references/ref_thema-sales.md) — Thema Sales

Operative Substanz (on-demand):

- [aktivierung](references/aktivierung.md) — Trigger-Liste + Konflikt-Abgrenzung zu Nachbar-Skills
- [vorgehen](references/vorgehen.md) — Default-Sequenz und Routing der Auswertung
- [pflicht-outputs](references/pflicht-outputs.md) — die fünf Pflicht-Outputs (Detail je Output)
- [output-strukturen](references/output-strukturen.md) — Datei-/Output-Konventionen (Naming via `oskar-organiser`)
- [schnittstellen](references/schnittstellen.md) — nachgelagerte Schnittstellen (outgoing edges only)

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

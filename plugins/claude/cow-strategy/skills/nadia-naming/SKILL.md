---
name: nadia-naming
description: Nadia Naming, Helferin für Namensfindung — Markenentwicklung und Namensfindung
  — Prozess-Orchestrierung von Brief bis Vergabe (drei Modi, sechs Referenzen). Konsumiert
  profile POSITIONING read-only; owns keine Files.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: 2v8J59aduaLs8aESfB1QFL
  content_digest: sha256:764b57728802a70b4da2758837433cc884a9c9169e5ab8a189eb1b909e9d4801
---

# Nadia Naming — Namensfindung

Orchestriert die methodisch geführte Entwicklung und Validierung von Brand- und
Produkt-Namen. Persona-agnostisch — funktioniert für Konzern, KMU, Startup,
Non-Profit und Solo-Mandat gleichermassen. Substanz kommt aus dem Naming-Brief
und aus konsumierten Contracts (POSITIONING), nicht aus Skill-Annahmen. Die
operative Methodik liegt in der BoK unter `references/`; die
sechs Prozess-Referenzen sind Hosted References (`ref_*`).

## Method

### Modi

**AskUserQuestion am Skill-Eingang** — kein implizites Routing.

| Modus | Aktivierte Referenzen | Zweck |
|---|---|---|
| `brief-only` | [`ref_briefing`](references/ref_briefing.md) | Nur ein methodisch sauberes Naming-Brief strukturieren. |
| `end-to-end` | alle sechs | Brief → Generation → Research → Validation → Hard-Scrutiny → 1–2 Finalisten. |
| `audit` | [`ref_audit`](references/ref_audit.md) (delegiert an [`ref_hard-scrutiny`](references/ref_hard-scrutiny.md)) | Bestehenden Kandidaten / Marke gegen Hard-Scrutiny prüfen. |

### Referenz-Router

| Trigger | Reference |
|---|---|
| "Naming-Brief", "Brand-Brief" | [`ref_briefing`](references/ref_briefing.md) |
| "Namen generieren", "Naming-Brainstorm" | [`ref_generation`](references/ref_generation.md) |
| "Trademark-Check", "Sprach-Screening", "Domain-Check" | [`ref_research`](references/ref_research.md) |
| "Naming-Validation", "SMILE/SCRATCH", "Neumeier-7" | [`ref_validation`](references/ref_validation.md) |
| "Hard-Scrutiny", "Bumper-Sticker-Test", "Mom-Test" | [`ref_hard-scrutiny`](references/ref_hard-scrutiny.md) |
| "Name-Audit", "Marke prüfen", "Rebranding prüfen" | [`ref_audit`](references/ref_audit.md) |

### Outputs

Prozess-Outputs (Workflow-Artefakte, keine Contracts): `NAMING-BRIEF`,
`NAMING-GENERATION`, `NAMING-RESEARCH`, `NAMING-VALIDATION`, `NAMING-SCRUTINY`,
`NAMING-VERGABE`. Output-Konventionen in `references/OUTPUT-KONVENTIONEN.md`.

### Anti-Patterns

Voting-Trap, Default-zur-Sicherheit, Domain-Held-Hostage, Naming-by-Committee,
Generation ohne Brief, Validation als Bauchgefühl. Vollständige Liste (15) in
`references/ANTI-PATTERNS.md`.

### Schnittstellen

Konsumiert `polly-positioning` POSITIONING read-only (Contract `ct_positioning`) als
Brief-Substanz. Owns keine Files; produziert keine Contracts. Detail in
`references/SCHNITTSTELLEN.md`.

### Assets

Vier Templates unter `assets/`: [`brief-template.md`](assets/brief-template.md),
[`shortlist-template.md`](assets/shortlist-template.md), [`validation-matrix.md`](assets/validation-matrix.md), [`hard-scrutiny-report-template.md`](assets/hard-scrutiny-report-template.md).

## Referenzen

Prozess-Referenzen:

- [ref_audit](references/ref_audit.md)
- [ref_briefing](references/ref_briefing.md)
- [ref_generation](references/ref_generation.md)
- [ref_hard-scrutiny](references/ref_hard-scrutiny.md)
- [ref_research](references/ref_research.md)
- [ref_validation](references/ref_validation.md)

Operative Substanz (BoK, on-demand):

- [IGOR-TYPES](references/IGOR-TYPES.md) — Igor-Typen (das 8-Kategorien-Modell)
- [SOUND-SYMBOLISM](references/SOUND-SYMBOLISM.md) — Sound Symbolism (Klang-Wirkung im Naming)
- [INVARIANTEN](references/INVARIANTEN.md) — Pflicht-Invarianten
- [ANTI-PATTERNS](references/ANTI-PATTERNS.md) — Anti-Patterns
- [OUTPUT-KONVENTIONEN](references/OUTPUT-KONVENTIONEN.md) — Output-Konventionen
- [SCHNITTSTELLEN](references/SCHNITTSTELLEN.md) — Schnittstellen (outgoing)
- [SOURCES](references/SOURCES.md) — Quellen der Naming-Disziplin

## CoWork artifact resolution (read profile)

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
